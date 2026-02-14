from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import InventoryItem
from .serializers import InventoryItemSerializer
from .ml.predictor import predict_risk


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def inventory_items(request):
    """
    GET  -> List all inventory items
    POST -> Create a new inventory item
    """

    if request.method == 'GET':
        items = InventoryItem.objects.all()
        serializer = InventoryItemSerializer(items, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method == 'POST':
        serializer = InventoryItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def inventory_risk_report(request):
    """
    GET -> AI-powered inventory risk report
    """

    report = []

    for item in InventoryItem.objects.all():
        report.append({
            "item": item.name,
            "sku": item.sku,
            "risk": predict_risk(item),
        })

    return Response(report, status=status.HTTP_200_OK)
