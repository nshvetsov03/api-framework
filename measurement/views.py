from rest_framework import generics
from .models import Sensor, Measurement
from .serializers import SensorSerializer, SensorDetailSerializer, MeasurementSerializer


class SensorListView(generics.ListCreateAPIView):
    """Список датчиков + создание нового"""
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer


class SensorDetailView(generics.RetrieveUpdateAPIView):
    """Получение, обновление датчика с измерениями"""
    queryset = Sensor.objects.prefetch_related('measurements')
    serializer_class = SensorDetailSerializer


class MeasurementCreateView(generics.CreateAPIView):
    """Добавление нового измерения"""
    queryset = Measurement.objects.all()
    serializer_class = MeasurementSerializer