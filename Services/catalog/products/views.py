from rest_framework.decorators import api_view
from rest_framework.response import Response


products = [
    {
        "id": 1,
        "name": "Gaming Mouse",
        "price": 299.99,
    },
    {
        "id": 2,
        "name": "Mechanical Keyboard",
        "price": 799.99,
    },
    {
        "id": 3,
        "name": "Gaming Headset",
        "price": 499.99,
    },
]


@api_view(["GET"])
def get_products(request):
    return Response(products)


@api_view(["GET"])
def get_product(request, product_id):
    for product in products:
        if product["id"] == product_id:
            return Response(product)

    return Response(
        {"error": "Product not found"},
        status=404,
    )
