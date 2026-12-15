from rest_framework.generics import (
    ListAPIView,
    CreateAPIView,
    UpdateAPIView,
    DestroyAPIView,
    RetrieveAPIView,
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView,
)

from .models import Avtosalon, Transport
from .serializers import AvtosalonSerializer, TransportSerializer


# ----------- Avtosalon -----------
class AvtosalonListAPIView(ListAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer


class AvtosalonCreateAPIView(CreateAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer


class AvtosalonEditAPIView(UpdateAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer


class AvtosalonDeleteAPIView(DestroyAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer


class AvtosalonDetailAPIView(RetrieveAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer


class AvtosalonListCreateAPIView(ListCreateAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer


class AvtosalonMixedAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer


# ----------- Transport -----------
class TransportListAPIView(ListAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer


class TransportCreateAPIView(CreateAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer


class TransportEditAPIView(UpdateAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer


class TransportDeleteAPIView(DestroyAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer


class TransportDetailAPIView(RetrieveAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer


class TransportListCreateAPIView(ListCreateAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer


class TransportMixedAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer
