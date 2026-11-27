from rest_framework.decorators import api_view
from rest_framework.response import Response
from .repository import ProductRepository

repository = ProductRepository()


@api_view(["GET", "POST"])
def get_products(request):
    if request.method == "GET":
        return Response(repository.get_all())
    
    elif request.method == "POST":
        name = request.data.get("name")
        price = request.data.get("price")
        
        if not name or price is None:
            return Response(
                {"error": "Name and price are required"},
                status=400,
            )
        
        try:
            price = float(price)
        except (ValueError, TypeError):
            return Response(
                {"error": "Price must be a number"},
                status=400,
            )
        
        product = repository.create(name, price)
        return Response(product, status=201)


@api_view(["GET", "PUT", "DELETE"])
def get_product(request, product_id):
    if request.method == "GET":
        product = repository.get_by_id(product_id)
        if product:
            return Response(product)
        return Response(
            {"error": "Product not found"},
            status=404,
        )
    
    elif request.method == "PUT":
        product = repository.get_by_id(product_id)
        if not product:
            return Response(
                {"error": "Product not found"},
                status=404,
            )
        
        name = request.data.get("name")
        price = request.data.get("price")
        
        if price is not None:
            try:
                price = float(price)
            except (ValueError, TypeError):
                return Response(
                    {"error": "Price must be a number"},
                    status=400,
                )
        
        updated_product = repository.update(product_id, name, price)
        return Response(updated_product)
    
    elif request.method == "DELETE":
        if repository.delete(product_id):
            return Response(status=204)
        return Response(
            {"error": "Product not found"},
            status=404,
        )
