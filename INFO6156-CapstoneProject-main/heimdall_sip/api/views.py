# api/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import viewsets,generics, permissions
from .models import User, Camera, CameraVideo, CameraImg, CameraVideoMaster
from .serializers import (
    UserSerializer,
    CameraSerializer,
    CameraVideoSerializer,
    CameraImgSerializer,
    CameraVideoMasterSerializer,
    RegisterSerializer
)

# ReadOnly para no permitir la creación de usuarios desde cualquier lugar
class UserViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class CameraViewSet(viewsets.ModelViewSet):
    queryset = Camera.objects.all()
    serializer_class = CameraSerializer

class CameraVideoViewSet(viewsets.ModelViewSet):
    queryset = CameraVideo.objects.all()
    serializer_class = CameraVideoSerializer
    permission_classes = [permissions.AllowAny] 

class CameraImgViewSet(viewsets.ModelViewSet):
    queryset = CameraImg.objects.all()
    serializer_class = CameraImgSerializer

class CameraVideoMasterViewSet(viewsets.ModelViewSet):
    queryset = CameraVideoMaster.objects.all()
    serializer_class = CameraVideoMasterSerializer

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    # Permitir que cualquier usuario (incluso no autenticado) acceda a esta vista
    permission_classes = (permissions.AllowAny,)
    serializer_class = RegisterSerializer

class CameraViewSet(viewsets.ModelViewSet):
    queryset = Camera.objects.all()
    serializer_class = CameraSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    # Especifica el campo 'iduser' para el filtrado
    filterset_fields = ['iduser']

class MeView(APIView):
    # Requiere que el usuario esté autenticado con un token
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        # DRF automáticamente pone el usuario autenticado en request.user
        serializer = UserSerializer(request.user)
        return Response(serializer.data)