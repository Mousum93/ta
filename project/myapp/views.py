from django.shortcuts import render
from django.contrib.auth.models import User 
from myapp.serializer import * 
from rest_framework.response import Response 
from rest_framework.decorators import api_view,permission_classes 
from rest_framework.permissions import IsAuthenticated
# Create your views here.
@api_view(['POST'])
def Post(request):
    ser = UserSerializer(data=request.data)
    if ser.is_valid():
        ser.save()
        return Response({"data":ser.data})
    else:
        return Response({"error":ser.errors})
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def Get(request):
    se = User.objects.all()
    ser = UserSerializer(se,many=True)
    return Response({"data":ser.data})