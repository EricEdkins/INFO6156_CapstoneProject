# api/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from . import views

# Crear un router y registrar nuestros viewsets.
router = DefaultRouter()
router.register(r'users', views.UserViewSet)
router.register(r'cameras', views.CameraViewSet)
router.register(r'camera-videos', views.CameraVideoViewSet)
router.register(r'camera-images', views.CameraImgViewSet)
router.register(r'camera-video-masters', views.CameraVideoMasterViewSet)

# Las URLs de la API son determinadas automáticamente por el router.
urlpatterns = [
    path('', include(router.urls)),
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', obtain_auth_token, name='login'),
    path('me/', views.MeView.as_view(), name='me'),
]