# heimdall_sip/urls.py
from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

urlpatterns = [
    path('admin/', admin.site.urls),
    # URLs de tu API
    path('api/', include('api.urls')),
    
    # URLs para la documentación con drf-spectacular
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    # Interfaz de Swagger UI:
    path('api/schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    # Interfaz de Redoc (alternativa):
    path('api/schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]