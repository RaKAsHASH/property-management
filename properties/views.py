# Create your views here
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404

from .models import Property, Unit
from .serializers import PropertySerializer, UnitSerializer
from rest_framework.exceptions import ValidationError


class PropertyListCreateView(APIView):
    def get(self, request):
        properties = Property.objects.order_by("created_at")
        serializer = PropertySerializer(properties, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PropertySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class PropertyDetailView(APIView):
    def get(self, request, property_id):
        prop = get_object_or_404(Property, pk=property_id)
        serializer = PropertySerializer(prop)
        return Response(serializer.data)


class PropertyUnitCreateView(APIView):
    def post(self, request, property_id):
        prop = get_object_or_404(Property, pk=property_id) 

        unit = UnitSerializer(data=request.data)
        unit.is_valid(raise_exception=True)

        unit_number = unit.validated_data["unit_number"]
        if Unit.objects.filter(property=prop, unit_number=unit_number).exists():
            raise ValidationError(
                {"unit_number": "A unit with this number already exists in this property"}
            )

        unit.save(property=prop)
        return Response(unit.data, status=status.HTTP_201_CREATED)


class UnitListView(APIView):
    def get(self, request):
        units = Unit.objects.order_by("created_at")
        status_filter = request.query_params.get("status")
        if status_filter:
            units = units.filter(status=status_filter)
        unit = UnitSerializer(units, many=True)
        return Response(unit.data)