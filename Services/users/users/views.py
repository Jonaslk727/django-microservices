from rest_framework.decorators import api_view
from rest_framework.response import Response
from .repository import UserRepository

repository = UserRepository()


@api_view(["GET", "POST"])
def get_users(request):
    if request.method == "GET":
        return Response(repository.get_all())
    
    elif request.method == "POST":
        username = request.data.get("username")
        email = request.data.get("email")
        first_name = request.data.get("first_name", "")
        last_name = request.data.get("last_name", "")
        
        if not username or not email:
            return Response(
                {"error": "Username and email are required"},
                status=400,
            )
        
        user = repository.create(username, email, first_name, last_name)
        return Response(user, status=201)


@api_view(["GET", "PUT", "DELETE"])
def get_user(request, user_id):
    if request.method == "GET":
        user = repository.get_by_id(user_id)
        if user:
            return Response(user)
        return Response(
            {"error": "User not found"},
            status=404,
        )
    
    elif request.method == "PUT":
        user = repository.get_by_id(user_id)
        if not user:
            return Response(
                {"error": "User not found"},
                status=404,
            )
        
        username = request.data.get("username")
        email = request.data.get("email")
        first_name = request.data.get("first_name")
        last_name = request.data.get("last_name")
        
        updated_user = repository.update(user_id, username, email, first_name, last_name)
        return Response(updated_user)
    
    elif request.method == "DELETE":
        if repository.delete(user_id):
            return Response(status=204)
        return Response(
            {"error": "User not found"},
            status=404,
        )
