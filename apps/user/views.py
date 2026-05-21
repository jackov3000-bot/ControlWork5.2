from django.shortcuts import render
from rest_framework import generics, status, viewsets
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter
from rest_framework.pagination import PageNumberPagination

from .models import User, Todo
from .serializers import RegisterSerializer, CustomTokenObtainPairSerializer, TodoSerializer


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer


class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer



class TodoPagination(PageNumberPagination):
    page_size = 10  
    page_size_query_param = 'page_size'


class TodoViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = TodoSerializer
    pagination_class = TodoPagination
    
    backend_filters = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['status'] 
    ordering_fields = ['created_at', 'updated_at']
    ordering = ['created_at']

    def get_queryset(self):
        return Todo.objects.filter(user=self.request.user)

# Create your views here.
