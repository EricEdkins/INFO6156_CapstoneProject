from rest_framework import authentication
from rest_framework import exceptions
from django.contrib.auth import authenticate
from .models import User

class MySQLAuth(authentication.BaseAuthentication):
    def authenticate(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return None

        try:
            user = authenticate(username=username, password=password)
            if user is None:
                raise exceptions.AuthenticationFailed('Invalid username/password')
            
            return (user, None)
        except User.DoesNotExist:
            raise exceptions.AuthenticationFailed('Invalid username/password')
