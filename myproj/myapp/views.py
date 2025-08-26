from django.shortcuts import render
from myapp.models import studentList
from myapp.serializer import studentSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.core import exceptions

# Create your views here.
@api_view(['GET'])
def getList(request):
    users = studentList.objects.all()
    serializer = studentSerializer(users,many=True)
    return Response(serializer.data)

@api_view(['POST'])
def createData(request):
    
    serializer = studentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PATCH','PUT','DELETE'])
def getSingle(request,pk):
    try:
        user = studentList.objects.get(pk=pk)
    except studentList.DoesNotExist:
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    if request.method == 'GET':
        serializer = studentSerializer(user)
        return Response(serializer.data)
    elif request.method == 'PATCH':
        serializer = studentSerializer(user,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'PUT':
        serializer = studentSerializer(user,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
