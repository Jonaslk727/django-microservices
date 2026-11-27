import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .repository import OrderRepository
import os

CATALOG_SERVICE_URL = os.getenv(
    "CATALOG_SERVICE_URL",
    "http://127.0.0.1:8001"
)

repository = OrderRepository()


@api_view(["GET", "POST"])
def get_orders(request):
    if request.method == "GET":
        return Response(repository.get_all())
    
    elif request.method == "POST":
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

        order = repository.create(
            product["id"],
            product["name"],
            quantity,
            product["price"],
            product["price"] * quantity,
            "created"
        )
        return Response(order, status=201)


@api_view(["GET", "PUT", "DELETE"])
def get_order(request, order_id):
    if request.method == "GET":
        order = repository.get_by_id(order_id)
        if order:
            return Response(order)
        return Response(
            {"error": "Order not found"},
            status=404,
        )
    
    elif request.method == "PUT":
        order = repository.get_by_id(order_id)
        if not order:
            return Response(
                {"error": "Order not found"},
                status=404,
            )
        
        status = request.data.get("status")
        if status is None:
            return Response(
                {"error": "Status is required"},
                status=400,
            )
        
        updated_order = repository.update(order_id, status)
        return Response(updated_order)
    
    elif request.method == "DELETE":
        if repository.delete(order_id):
            return Response(status=204)
        return Response(
            {"error": "Order not found"},
            status=404,
        )
