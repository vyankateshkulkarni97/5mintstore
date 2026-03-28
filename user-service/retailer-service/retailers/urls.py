from django.urls import path
from .views import (
    RetailerCreateView,
    RetailerListView,
    RetailerDetailView,
    StoreTimingCreateView,
    StoreTimingListView,
    StoreTimingDetailView
)

urlpatterns = [

    path('retailers/', RetailerCreateView.as_view()),
    path('retailers/list/', RetailerListView.as_view()),
    path('retailers/<int:pk>/', RetailerDetailView.as_view()),

    path('store-timing/', StoreTimingCreateView.as_view()),
    path('store-timing/list/', StoreTimingListView.as_view()),
    path('store-timing/<int:pk>/', StoreTimingDetailView.as_view()),

]