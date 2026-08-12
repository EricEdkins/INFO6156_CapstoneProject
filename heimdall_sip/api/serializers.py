# api/serializers.py
from rest_framework import serializers
from .models import User, Camera, CameraVideo, CameraImg, CameraVideoMaster

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email']

class CameraSerializer(serializers.ModelSerializer):
    class Meta:
        model = Camera
        fields = '__all__' # Incluir todos los campos del modelo

class CameraVideoSerializer(serializers.ModelSerializer):
    class Meta:
        model = CameraVideo
        fields = '__all__'

class CameraImgSerializer(serializers.ModelSerializer):
    class Meta:
        model = CameraImg
        fields = '__all__'

class CameraVideoMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = CameraVideoMaster
        fields = '__all__'

class RegisterSerializer(serializers.ModelSerializer):
    # Añadimos un campo extra para confirmar la contraseña
    password2 = serializers.CharField(style={'input_type': 'password'}, write_only=True)

    class Meta:
        model = User
        # Campos que el usuario enviará para registrarse
        fields = ['username', 'email', 'password', 'password2']
        extra_kwargs = {
            'password': {'write_only': True} # Para que no se pueda leer la contraseña
        }

    # Sobrescribimos el método de validación
    def validate(self, data):
        password = data.get('password')
        password2 = data.get('password2')

        if password != password2:
            raise serializers.ValidationError({"password": "Las contraseñas no coinciden."})
        
        # Eliminamos password2 de los datos porque ya no lo necesitamos
        data.pop('password2')
        return data

    # Sobrescribimos el método de creación
    def create(self, validated_data):
        # Usamos create_user para que la contraseña se guarde encriptada (hashed)
        user = User.objects.create_user(**validated_data)
        return user
