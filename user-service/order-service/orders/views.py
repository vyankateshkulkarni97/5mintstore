from rest_framework import generics
from .models import Cart, CartItem, Order, OrderItem
from .serializers import (
    CartSerializer,
    CartItemSerializer,
    OrderSerializer,
    OrderItemSerializer
)


# CART

class CartCreateView(generics.CreateAPIView):

    queryset = Cart.objects.all()
    serializer_class = CartSerializer


class CartListView(generics.ListAPIView):

    queryset = Cart.objects.all()
    serializer_class = CartSerializer


# CART ITEMS

class CartItemCreateView(generics.CreateAPIView):

    queryset = CartItem.objects.all()
    serializer_class = CartItemSerializer


class CartItemListView(generics.ListAPIView):

    queryset = CartItem.objects.all()
    serializer_class = CartItemSerializer


# ORDER

class OrderCreateView(generics.CreateAPIView):

    queryset = Order.objects.all()
    serializer_class = OrderSerializer


class OrderListView(generics.ListAPIView):

    queryset = Order.objects.all()
    serializer_class = OrderSerializer


class OrderDetailView(generics.RetrieveAPIView):

    queryset = Order.objects.all()
    serializer_class = OrderSerializer


class OrderStatusUpdateView(generics.UpdateAPIView):

    queryset = Order.objects.all()
    serializer_class = OrderSerializer