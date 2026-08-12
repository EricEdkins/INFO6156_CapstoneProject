# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models
from django.contrib.auth.models import AbstractUser
import string
import random


class Camera(models.Model):
    iduser = models.IntegerField(db_column='idUser', blank=True, null=True)
    # Cambiamos la definición de alias para que funcione con el código generado
    alias = models.CharField(max_length=6, blank=True, unique=True)
    url = models.CharField(max_length=100, blank=True, null=True)
    urlrtsp = models.CharField(max_length=100, blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    name = models.CharField(max_length=100, blank=True, null=True)

    def save(self, *args, **kwargs):
        # Si el campo 'alias' está vacío cuando se guarda...
        if not self.alias:
            # ...genera un código aleatorio de 6 letras mayúsculas.
            self.alias = ''.join(random.choices(string.ascii_uppercase, k=6))
            # Bucle para asegurar que el alias generado no exista ya
            while Camera.objects.filter(alias=self.alias).exists():
                self.alias = ''.join(random.choices(string.ascii_uppercase, k=6))
        # Llama al método save() original para guardar el objeto en la base de datos
        super().save(*args, **kwargs)



class CameraImg(models.Model):
    idcameravideo = models.IntegerField(db_column='idCameraVideo', blank=True, null=True)  # Field name made lowercase.
    nameimg = models.CharField(db_column='nameImg', max_length=100, blank=True, null=True)  # Field name made lowercase.
    state = models.IntegerField(blank=True, null=True)
    description = models.CharField(max_length=100, blank=True, null=True)
    detail = models.CharField(max_length=100, blank=True, null=True)
    tagtime = models.CharField(db_column='tagTime', max_length=100, blank=True, null=True)  # Field name made lowercase.

    pass


class CameraVideo(models.Model):
    iduser = models.IntegerField(db_column='idUser', blank=True, null=True)  # Field name made lowercase.
    idcamera = models.IntegerField(db_column='idCamera', blank=True, null=True)  # Field name made lowercase.
    namevideo = models.CharField(db_column='nameVideo', max_length=100, blank=True, null=True)  # Field name made lowercase.
    state = models.IntegerField(blank=True, null=True)

    pass


class CameraVideoMaster(models.Model):
    iduser = models.IntegerField(db_column='idUser', blank=True, null=True)  # Field name made lowercase.
    idcamera = models.IntegerField(db_column='IdCamera', blank=True, null=True)  # Field name made lowercase.
    reporttime = models.CharField(db_column='reportTime', max_length=100, blank=True, null=True)  # Field name made lowercase.

    pass


class User(AbstractUser):
    # ¡No necesitas añadir ningún campo aquí!
    # Django ya gestiona username, password, email, first_name, last_name, date_joined, etc.
    # El objetivo es usar los campos de Django, no los de tu tabla antigua.
    pass