from django.urls import path
from .views import (
    CartCreateView,
    CartListView,
    CartItemCreateView,
    CartItemListView,
    OrderCreateView,
    OrderListView,
    OrderDetailView,
    OrderStatusUpdateView
)

urlpatterns = [

    path('cart/', CartCreateView.as_view()),
    path('cart/list/', CartListView.as_view()),

    path('cart-item/', CartItemCreateView.as_view()),
    path('cart-item/list/', CartItemListView.as_view()),

    path('orders/', OrderCreateView.as_view()),
    path('orders/list/', OrderListView.as_view()),

    path('orders/<int:pk>/', OrderDetailView.as_view()),

    path('orders/<int:pk>/status/', OrderStatusUpdateView.as_view()),

]