from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import *
# Create your views here.

from .serializers import *
# show data logic
@api_view(['GET'])
def show(request):
    students = Student_db.objects.all()
    serializer = StudentSerializer(students, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def show_individual(request, id):
    df = Student_db.objects.get(id=id)
    serializer = StudentSerializer(df, many=False)
    return Response(serializer.data)
        
@api_view(['POST'])
def register(request):
    serializer = StudentSerializer(data=request.data, many=False)
    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data)

@api_view(['POST'])
def update(request, id):
    student = Student_db.objects.get(id=id)
    serializer = StudentSerializer(instance=student, data=request.data, many=False)
    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data)

@api_view(['DELETE'])
def delete(request, id):
    student = Student_db.objects.get(id=id)
    student.delete()
    return Response("Item deleted successfully")
