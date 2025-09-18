from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Job, Category
from .serializers import JobSerializer, CategorySerializer

class JobListCreateView(generics.ListCreateAPIView):
    queryset = Job.objects.all().order_by('-post_date')
    serializer_class = JobSerializer

class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

