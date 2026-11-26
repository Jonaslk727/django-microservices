import requests

from rest_framework.decorators import api_view
from rest_framework.response import Response
 
# Environment variable for the catalog service URL
import os
# Get the catalog service URL from the environment variable, defaulting to localhost if not set
CATALOG_SERVICE_URL = os.getenv(
    "CATALOG_SERVICE_URL",
    "http://127.0.0.1:8001"
)


@api_view(["POST"])
def create_order(request):

    product_id = request.data.get("product_id")
    quantity = request.data.get("quantity", 1)

    if not isinstance(product_id, int) or not isinstance(quantity, int):
        return Response(
            {"error": "Product ID and quantity must be integers"},
            status=400,
        )

    if quantity < 1:
        return Response(
            {"error": "Quantity must be at least 1"},
            status=400,
        )

    try:
        response = requests.get(
            f"{CATALOG_SERVICE_URL}/products/{product_id}/",
            timeout=3,
        )

        if response.status_code == 404:
            return Response(
                {"error": "Product does not exist"},
                status=404,
            )

        response.raise_for_status()
        product = response.json()

    except requests.RequestException:
        return Response(
            {"error": "Catalog Service is unavailable"},
            status=503,
        )

    order = {
        "product_id": product["id"],
        "product_name": product["name"],
        "quantity": quantity,
        "unit_price": product["price"],
        "total_price": product["price"] * quantity,
        "status": "created",
    }

    return Response(order, status=201)