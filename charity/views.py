from django.shortcuts import render

from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Charity
from .serializers import CharitySerializer

@api_view(['GET'])
def home_page(request):
    return Response({"message": "Welcome to the Charity API"})

@api_view(['GET'])
def charity_list(request):
    charities = Charity.objects.all()
    serializer = CharitySerializer(charities, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def add_charity(request):
    serializer = CharitySerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(
            {"message": "Charity record created successfully", "data": serializer.data},
            status=status.HTTP_201_CREATED
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
@api_view(['GET'])
def get_charity(request, id):
    charity = get_object_or_404(Charity, id=id)
    serializer = CharitySerializer(charity)
    return Response(serializer.data)
