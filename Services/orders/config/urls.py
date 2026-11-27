from django.contrib import admin
from django.urls import path
from orders import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('orders/', views.get_orders, name='get_orders'),
    path('orders/<int:order_id>/', views.get_order, name='get_order'),
]
