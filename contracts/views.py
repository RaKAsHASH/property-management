
from django.utils import timezone
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Contract
from .serializers import ContractSerializer


class ContractListCreateView(APIView):
    def get(self, request):
        contracts = Contract.objects.select_related("member", "unit").order_by("created_at")
        if request.query_params.get("active") == "true":
            today = timezone.localdate()
            contracts = contracts.filter(start_date__lte=today, end_date__gte=today)
        serializer = ContractSerializer(contracts, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ContractSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)