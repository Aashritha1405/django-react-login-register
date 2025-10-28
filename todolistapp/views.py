from django.shortcuts import render
from .models import Myuser
from  rest_framework.decorators import api_view,permission_classes 
from rest_framework import status 
from rest_framework.response import Response
from .serializers import UserSer
from django.contrib.auth.models import User


@api_view(['POST'])
def register(request):
    serializer=UserSer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        # data=User.objects.create_user(username=request.data.get("username"),password=request.data.get("password"))
        return Response({"msg":"register sucessfull"},status=status.HTTP_200_OK)
    return Response(serializer.errors)
    
     
    

