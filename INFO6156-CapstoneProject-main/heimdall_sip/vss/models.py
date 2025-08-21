from django.db import models
import uuid
# Create your models here.

class Camera(models.Model):
    STREAM_TYPES = [
        ('rtsp', 'RTSP'),
        ('webrtc', 'WebRTC'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=255, help_text="IP address or URL to access the camera")
    port = models.IntegerField(default=8554)
    path = models.CharField(max_length=200, default='')
    username = models.CharField(max_length=50, blank=True, null=True)
    password = models.CharField(max_length=50, blank=True, null=True)
    stream_type = models.CharField(max_length=10, choices=STREAM_TYPES, default='rtsp')
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    @property
    def stream_url(self):
        """Generate the complete stream URL"""
        if self.stream_type == 'rtsp':
            if self.username and self.password:
                return f"rtsp://{self.username}:{self.password}@{self.address}:{self.port}/{self.path}"
            else:
                return f"rtsp://{self.address}:{self.port}/{self.path}"
        elif self.stream_type == 'webrtc':
            return f"http://{self.address}:{self.port}/{self.path}"
        return ""

# Create your models here.
