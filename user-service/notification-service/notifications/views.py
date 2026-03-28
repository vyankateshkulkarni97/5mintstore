from rest_framework import generics
from .models import Notification, NotificationLog
from .serializers import NotificationSerializer, NotificationLogSerializer


# CREATE NOTIFICATION

class NotificationCreateView(generics.CreateAPIView):

    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer


# LIST NOTIFICATIONS

class NotificationListView(generics.ListAPIView):

    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer


# NOTIFICATION DETAIL

class NotificationDetailView(generics.RetrieveAPIView):

    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer


# UPDATE STATUS

class NotificationStatusUpdateView(generics.UpdateAPIView):

    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer


# LOGS

class NotificationLogCreateView(generics.CreateAPIView):

    queryset = NotificationLog.objects.all()
    serializer_class = NotificationLogSerializer


class NotificationLogListView(generics.ListAPIView):

    queryset = NotificationLog.objects.all()
    serializer_class = NotificationLogSerializer