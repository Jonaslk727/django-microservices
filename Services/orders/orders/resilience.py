import os
import threading
import time

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


CATALOG_SERVICE_URL = os.getenv(
    "CATALOG_SERVICE_URL",
    "http://127.0.0.1:8001",
).rstrip("/") # removes trailing slash from the URL

REQUEST_TIMEOUT = (0.5, 1.0) # timeout for requests in seconds (connect timeout, read timeout)
MAX_RETRIES = 2
CIRCUIT_FAILURE_THRESHOLD = 3
CIRCUIT_RESET_TIMEOUT = 15


class CatalogUnavailable(Exception):
    """Raised when Catalog cannot serve a request right now."""


class CircuitBreaker:
    def __init__(self, failure_threshold, reset_timeout):
        self.failure_threshold = failure_threshold
        self.reset_timeout = reset_timeout
        self._failure_count = 0
        self._opened_at = None
        self._probe_in_flight = False
        self._lock = threading.Lock()

    def call(self, operation, *args):
        is_probe = False
        with self._lock: # lock to ensure thread safety
            if self._opened_at is not None: # if circuit breaker is open
                if (
                    time.monotonic() - self._opened_at < self.reset_timeout
                    or self._probe_in_flight
                ):
                    raise CatalogUnavailable("Catalog circuit is open")

                self._probe_in_flight = True
                is_probe = True

        try:
            result = operation(*args)
        except requests.HTTPError as error:
            if error.response is not None and error.response.status_code < 500:
                self._record_success()
            else:
                self._record_failure(is_probe)
            raise
        except requests.RequestException:
            self._record_failure(is_probe)
            raise
        else:
            self._record_success()
            return result
        finally:
            if is_probe:
                with self._lock:
                    self._probe_in_flight = False

    def _record_failure(self, is_probe):
        with self._lock:
            self._failure_count += 1
            if is_probe or self._failure_count >= self.failure_threshold:
                self._opened_at = time.monotonic() # opens sercut breaker

    def _record_success(self):
        with self._lock:
            self._failure_count = 0 # resets failure count
            self._opened_at = None # resets circuit breaker to closed state


class CatalogClient:
    def __init__(
        self,
        base_url=CATALOG_SERVICE_URL,
        failure_threshold=CIRCUIT_FAILURE_THRESHOLD,
        reset_timeout=CIRCUIT_RESET_TIMEOUT,):

        self.base_url = base_url.rstrip("/") # removes trailing slash from base_url
        self._breaker = CircuitBreaker(failure_threshold, reset_timeout) # creates a new circuit breaker
        self._thread_local = threading.local() # creates a thread-local storage for the session

    def get_product(self, product_id):
        try:
            return self._breaker.call(self._request_product, product_id)
        except requests.RequestException as error:
            raise CatalogUnavailable("Catalog request failed") from error

    def _request_product(self, product_id):
        response = self._get_session().get(
            f"{self.base_url}/products/{product_id}/",
            timeout=REQUEST_TIMEOUT,
        )
        if response.status_code == 404:
            return None

        response.raise_for_status()
        return response.json()

    def _get_session(self):
        session = getattr(self._thread_local, "session", None)
        if session is None:
            retry = Retry(
                total=MAX_RETRIES,
                connect=MAX_RETRIES,
                read=MAX_RETRIES,
                status=MAX_RETRIES,
                backoff_factor=0.1,
                status_forcelist=(502, 503, 504),
                allowed_methods=frozenset({"GET"}),
                respect_retry_after_header=True,
            )
            adapter = HTTPAdapter(max_retries=retry)
            session = requests.Session()
            session.mount("http://", adapter)
            session.mount("https://", adapter)
            self._thread_local.session = session

        return session


catalog_client = CatalogClient()
