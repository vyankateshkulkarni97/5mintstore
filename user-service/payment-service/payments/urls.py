from django.urls import path
from .views import (
    PaymentCreateView,
    PaymentListView,
    PaymentDetailView,
    PaymentStatusUpdateView,
    PaymentLogCreateView,
    PaymentLogListView
)

urlpatterns = [

    path('payments/', PaymentCreateView.as_view()),
    path('payments/list/', PaymentListView.as_view()),
    path('payments/<int:pk>/', PaymentDetailView.as_view()),
    path('payments/<int:pk>/status/', PaymentStatusUpdateView.as_view()),

    path('payment-logs/', PaymentLogCreateView.as_view()),
    path('payment-logs/list/', PaymentLogListView.as_view()),
]