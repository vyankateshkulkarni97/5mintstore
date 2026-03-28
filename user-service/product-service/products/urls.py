from django.urls import path
from .views import (
    CategoryListCreateView,
    CategoryDetailView,
    ProductListCreateView,
    ProductDetailView,
    InventoryListCreateView,
    InventoryDetailView
)

urlpatterns = [

    path('categories/', CategoryListCreateView.as_view()),

    path('categories/<int:pk>/', CategoryDetailView.as_view()),

    path('products/', ProductListCreateView.as_view()),

    path('products/<int:pk>/', ProductDetailView.as_view()),

    path('inventory/', InventoryListCreateView.as_view()),

    path('inventory/<int:pk>/', InventoryDetailView.as_view()),

]