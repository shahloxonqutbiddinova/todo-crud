from django.urls import path

from .views import ProductListView, SingleProductView, UpdateProductView,CreateProductView, DeleteProductView



urlpatterns = [
    path("", ProductListView.as_view(), name = 'list-product'),
    path("detail/<int:pk>", SingleProductView.as_view(), name ='detail-product'),
    path("update/<int:pk>", UpdateProductView.as_view(), name ='update-product'),
    path("update/", CreateProductView.as_view(), name ='create-product'),
    path("delete/<int:pk>", DeleteProductView.as_view(), name ='delete-product'),
]