from rest_framework import serializers
from .models import StudentPerformance


class StudentPerformanceSerializer(serializers.ModelSerializer):
    """Serializer for StudentPerformance model"""
    class Meta:
        model = StudentPerformance
        fields = '__all__'
