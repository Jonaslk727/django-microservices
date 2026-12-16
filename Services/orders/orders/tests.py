from unittest.mock import Mock, patch

import requests
from django.test import SimpleTestCase
from requests.exceptions import HTTPError
from rest_framework.test import APIRequestFactory

from .resilience import (
    CatalogClient,
    CatalogUnavailable,
    CircuitBreaker,
)
from .views import get_orders


class CatalogResilienceTests(SimpleTestCase):
    def setUp(self):
        self.request_factory = APIRequestFactory()

    def test_catalog_request_uses_timeout_and_maps_not_found(self):
        client = CatalogClient(base_url="http://catalog:8001")
        response = Mock(status_code=404)
        session = Mock()
        session.get.return_value = response

        with patch.object(client, "_get_session", return_value=session):
            product = client.get_product(42)

        self.assertIsNone(product)
        session.get.assert_called_once_with(
            "http://catalog:8001/products/42/",
            timeout=(0.5, 1.0),
        )

    def test_retry_adapter_is_limited_to_get_requests(self):
        session = CatalogClient()._get_session()
        retry = session.get_adapter("http://").max_retries

        self.assertEqual(retry.total, 2)
        self.assertEqual(retry.status_forcelist, (502, 503, 504))
        self.assertEqual(retry.allowed_methods, frozenset({"GET"}))

    def test_breaker_opens_after_failures_and_recovers_on_probe(self):
        # Simulate a circuit breaker that opens after 2 failures and recovers after 5 seconds
        breaker = CircuitBreaker(failure_threshold=2, reset_timeout=5)
        failing_call = Mock(side_effect=requests.ConnectionError)

        # First two calls should fail and open the circuit breaker
        with patch("orders.resilience.time.monotonic", return_value=10):
            for _ in range(2):
                with self.assertRaises(requests.ConnectionError):
                    breaker.call(failing_call)

            # The third call should raise CatalogUnavailable
            with self.assertRaises(CatalogUnavailable):
                breaker.call(failing_call)

        with patch("orders.resilience.time.monotonic", return_value=16):
            self.assertEqual(breaker.call(lambda: "recovered"), "recovered") # passes through a lambda function that returns "recovered" if the circuit breaker is closed

    def test_client_error_does_not_open_breaker(self):
        breaker = CircuitBreaker(failure_threshold=1, reset_timeout=5)
        error = HTTPError(response=Mock(status_code=400))
        
        with self.assertRaises(HTTPError):
            breaker.call(Mock(side_effect=error))

        self.assertEqual(breaker.call(lambda: "still closed"), "still closed")

    def test_unavailable_catalog_returns_service_unavailable(self):
        request = self.request_factory.post(
            "/orders/",
            {"product_id": 42},
            format="json",
        )

        with patch(
            "orders.views.catalog_client.get_product",
            side_effect=CatalogUnavailable,
        ):
            response = get_orders(request)

        self.assertEqual(response.status_code, 503)

    def test_missing_product_returns_not_found(self):
        request = self.request_factory.post(
            "/orders/",
            {"product_id": 42},
            format="json",
        )

        with patch("orders.views.catalog_client.get_product", return_value=None):
            response = get_orders(request)

        self.assertEqual(response.status_code, 404)
