from django.db import connection
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def health_check(request):
    try:
        connection.ensure_connection()
        database_status = "connected"
    except Exception:
        database_status = "discconnected"

    return Response({
        "status" : "success",
        "message" : "BizPilot API is running",
        "database" : database_status
    })