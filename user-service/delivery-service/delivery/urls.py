from django.urls import path
from .views import (
    DeliveryBoyCreateView,
    DeliveryBoyListView,
    DeliveryBoyDetailView,
    DeliveryAssignView,
    DeliveryListView,
    DeliveryStatusUpdateView
)

urlpatterns = [

    path('delivery-boys/', DeliveryBoyCreateView.as_view()),
    path('delivery-boys/list/', DeliveryBoyListView.as_view()),
    path('delivery-boys/<int:pk>/', DeliveryBoyDetailView.as_view()),

    path('assign/', DeliveryAssignView.as_view()),
    path('deliveries/', DeliveryListView.as_view()),

    path('deliveries/<int:pk>/status/', DeliveryStatusUpdateView.as_view()),

]