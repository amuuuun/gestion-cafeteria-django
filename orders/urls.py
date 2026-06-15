from django.urls import path
from .views import order_create, order_list, order_detail, order_delete

urlpatterns = [
    path('', order_list, name='order_list'),
    path('create/', order_create, name='order_create'),
    path('<int:order_id>/', order_detail, name='order_detail'),
    path('<int:order_id>/delete/', order_delete, name='order_delete'),
]
