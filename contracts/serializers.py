from rest_framework import serializers

from .models import Contract
from .services import create_contract


class ContractSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contract
        fields = ["id", "member", "unit", "start_date", "end_date", "monthly_rent", "total_value", "created_at"]
        read_only_fields = ["total_value"]
        extra_kwargs = { "monthly_rent": {"required": False} }


    def validate(self, attrs):
        if attrs["end_date"] < attrs["start_date"]:
            raise serializers.ValidationError({"end_date": ["end_date should be less than   start_date."]})
        return attrs

    def create(self, validated_data):
        return create_contract(**validated_data)