import json
from pathlib import Path
from rest_framework import exceptions

def get_cameras_by_user(id_user):
    """Obtiene todas las cámaras asociadas a un usuario por su id"""
    try:
        id_user = int(id_user)
        cameras_file = Path(__file__).parent.parent / 'data' / 'camera.json'
        
        with open(cameras_file) as f:
            cameras = json.load(f)
        
        # Filtrar cámaras por idUser
        user_cameras = [cam for cam in cameras if cam['idUser'] == id_user]
        
        return user_cameras
        
    except ValueError:
        raise exceptions.ValidationError('idUser must be a valid integer')
    except FileNotFoundError:
        raise exceptions.NotFound('Camera data file not found')
    except Exception as e:
        raise exceptions.APIException(f'Error retrieving camera: {str(e)}')


def delete_camera(camera_id):
    """Elimina una cámara por su ID"""
    try:
        camera_id = int(camera_id)
        cameras_file = Path(__file__).parent.parent / 'data' / 'camera.json'
        
        with open(cameras_file) as f:
            cameras = json.load(f)
        
        # Buscar índice de la cámara
        camera_index = next((i for i, cam in enumerate(cameras) 
                          if cam['id'] == camera_id), None)
        
        if camera_index is None:
            raise exceptions.NotFound('Camera not found')
            
        # Eliminar cámara
        deleted_camera = cameras.pop(camera_index)
        
        # Guardar cambios
        with open(cameras_file, 'w') as f:
            json.dump(cameras, f, indent=4)
            
        return deleted_camera
        
    except ValueError:
        raise exceptions.ValidationError('Camera ID must be a valid integer')
    except Exception as e:
        raise exceptions.APIException(f'Error deleting camera: {str(e)}')


def create_camera(camera_data):
    """Crea una nueva cámara y la agrega al archivo JSON"""
    try:
        cameras_file = Path(__file__).parent.parent / 'data' / 'camera.json'
        
        with open(cameras_file) as f:
            cameras = json.load(f)
        
        # Generar nuevo ID (máximo existente + 1)
        new_id = max(cam['id'] for cam in cameras) + 1 if cameras else 1
        
        # Crear nueva cámara con valores por defecto
        new_camera = {
            'id': new_id,
            'status': 'online',
            'url_rtsp': f'rtsp://cctv.d3xlabs.com.ng:8554/camera{new_id}',
            **camera_data
        }
        
        # Validar campos requeridos
        required_fields = ['idUser', 'url', 'name', 'location', 'url_rtsp']
        for field in required_fields:
            if field not in new_camera:
                raise exceptions.ValidationError(f'Missing required field: {field}')
        
        cameras.append(new_camera)
        
        # Guardar cambios
        with open(cameras_file, 'w') as f:
            json.dump(cameras, f, indent=4)
            
        return new_camera
        
    except Exception as e:
        raise exceptions.APIException(f'Error creating camera: {str(e)}')


def get_camera_by_id(camera_id):
    """Obtiene una cámara específica por su ID"""
    try:
        camera_id = int(camera_id)
        cameras_file = Path(__file__).parent.parent / 'data' / 'camera.json'
        
        with open(cameras_file) as f:
            cameras = json.load(f)
        
        # Buscar cámara por ID
        camera = next((cam for cam in cameras if cam['id'] == camera_id), None)
        
        if not camera:
            raise exceptions.NotFound('Camera not found')
            
        return camera
        
    except ValueError:
        raise exceptions.ValidationError('Camera ID must be a valid integer')
    except Exception as e:
        raise exceptions.APIException(f'Error retrieving camera: {str(e)}')
