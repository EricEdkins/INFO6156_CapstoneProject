from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .camera import get_cameras_by_user, get_camera_by_id

class UserCamerasView(APIView):
    """Endpoint para obtener cámaras por usuario"""
    def get(self, request, user_id):
        try:
            cameras = get_cameras_by_user(user_id)
            return Response(cameras, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )


class DeleteCameraView(APIView):
    """Endpoint para eliminar cámaras"""
    def delete(self, request, camera_id):
        try:
            from .camera import delete_camera
            deleted_camera = delete_camera(camera_id)
            return Response(deleted_camera, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

class CameraDetailView(APIView):
    """Endpoint para obtener detalles de una cámara específica"""
    def get(self, request, camera_id):
        try:
            camera = get_camera_by_id(camera_id)
            return Response(camera, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_404_NOT_FOUND
            )


class CreateCameraView(APIView):
    """Endpoint para crear nuevas cámaras"""
    def post(self, request):
        try:
            from .camera import create_camera
            camera = create_camera(request.data)
            return Response(camera, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
