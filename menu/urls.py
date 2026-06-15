from django.urls import path
from .views import (
    product_list, product_create, product_update, product_delete,
    category_list, category_create, category_update, category_delete,
)

urlpatterns = [
    path('products/', product_list, name='product_list'),
    path('products/add/', product_create, name='product_create'),
    path('products/<int:product_id>/edit/', product_update, name='product_update'),
    path('products/<int:product_id>/delete/', product_delete, name='product_delete'),

    path('categories/', category_list, name='category_list'),
    path('categories/add/', category_create, name='category_create'),
    path('categories/<int:category_id>/edit/', category_update, name='category_update'),
    path('categories/<int:category_id>/delete/', category_delete, name='category_delete'),
]
