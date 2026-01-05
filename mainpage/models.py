from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Achievements(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='', default='default.png')