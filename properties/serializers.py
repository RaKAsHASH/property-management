from rest_framework import serializers

from .models import Property, Unit


class PropertySerializer(serializers.ModelSerializer):
    class Meta:
        model = Property
        fields = "__all__"


class UnitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Unit
        fields = ["id", "property", "unit_number", "monthly_rent", "status", "created_at"]
        read_only_fields = ["property", "status"]