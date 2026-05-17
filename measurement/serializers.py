from rest_framework import serializers
from .models import Sensor, Measurement


class MeasurementSerializer(serializers.ModelSerializer):
    """Сериализатор для измерений (вложенный)"""
    class Meta:
        model = Measurement
        fields = ['temperature', 'created_at', 'image']  # + image для доп. задания
        read_only_fields = ['created_at']


class SensorSerializer(serializers.ModelSerializer):
    """Краткий сериализатор для списка датчиков"""
    class Meta:
        model = Sensor
        fields = ['id', 'name', 'description']


class SensorDetailSerializer(serializers.ModelSerializer):
    """Подробный сериализатор: датчик + все его измерения"""
    measurements = MeasurementSerializer(read_only=True, many=True)

    class Meta:
        model = Sensor
        fields = ['id', 'name', 'description', 'measurements']