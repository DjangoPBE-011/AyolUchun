from django.shortcuts import render
from rest_framework.generics import ListAPIView, CreateAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated,AllowAny
from .models import Category
from .serializers import CategorySerializer

# Create your views here.

class CategoryListView(ListAPIView):
    permission_classes = [AllowAny]
    
    queryset = Category.objects.all()
    serializer_class = CategorySerializer