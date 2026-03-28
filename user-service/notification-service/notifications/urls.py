from django.urls import path
from .views import (
    NotificationCreateView,
    NotificationListView,
    NotificationDetailView,
    NotificationStatusUpdateView,
    NotificationLogCreateView,
    NotificationLogListView
)

urlpatterns = [

    path('notifications/', NotificationCreateView.as_view()),
    path('notifications/list/', NotificationListView.as_view()),
    path('notifications/<int:pk>/', NotificationDetailView.as_view()),
    path('notifications/<int:pk>/status/', NotificationStatusUpdateView.as_view()),

    path('notification-logs/', NotificationLogCreateView.as_view()),
    path('notification-logs/list/', NotificationLogListView.as_view()),
]