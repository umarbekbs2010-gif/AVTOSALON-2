from django.urls import path
from .views import (
    AvtosalonListAPIView, AvtosalonCreateAPIView, AvtosalonEditAPIView, AvtosalonDeleteAPIView,
    AvtosalonDetailAPIView, AvtosalonListCreateAPIView, AvtosalonMixedAPIView,
    TransportListAPIView, TransportCreateAPIView, TransportEditAPIView, TransportDeleteAPIView,
    TransportDetailAPIView, TransportListCreateAPIView, TransportMixedAPIView,
)

urlpatterns = [

    path('avtosalon/detail/<int:pk>/', AvtosalonDetailAPIView.as_view(), name='avtosalon-detail'),
    path('avtosalon/list-create/', AvtosalonListCreateAPIView.as_view(), name='avtosalon-list-create'),
    path('avtosalon/mixed/<int:pk>/', AvtosalonMixedAPIView.as_view(), name='avtosalon-mixed'),

    path('transport/detail/<int:pk>/', TransportDetailAPIView.as_view(), name='transport-detail'),
    path('transport/list-create/', TransportListCreateAPIView.as_view(), name='transport-list-create'),
    path('transport/mixed/<int:pk>/', TransportMixedAPIView.as_view(), name='transport-mixed'),
]