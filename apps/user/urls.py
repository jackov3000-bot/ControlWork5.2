from django.urls import path, include
from rest_framework.routers import SimpleRouter
from rest_framework_simplejwt.views import TokenRefreshView
from .views import RegisterView, CustomTokenObtainPairView, TodoViewSet

router = SimpleRouter(trailing_slash=False) 
router.register(r'todos', TodoViewSet, basename='todo')

urlpatterns = [
    path('auth/register', RegisterView.as_view(), name='auth_register'),
    path('auth/login', CustomTokenObtainPairView.as_view(), name='auth_login'),
    path('auth/refresh', TokenRefreshView.as_view(), name='auth_refresh'),
    
    path('', include(router.urls)),
]