
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import DemoData


@api_view(['GET'])
def home(request):
    return Response({
        "message": "Welcome to Django Backend!",
        "status": "success"
    })


@api_view(['GET'])
def db_demo(request):
    data = DemoData.objects.all().values(
        'id',
        'name',
        'email',
        'city'
    )

    return Response({
        "total_records": len(data),
        "data": list(data)
    })
