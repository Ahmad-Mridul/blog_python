from django.db import models
from datetime import datetime
# Create your models here.
class Blog(models.Model):
    title = models.CharField(max_length=200)
    created_at = models.DateTimeField(default=datetime.now(),blank=True)
    body = models.CharField(max_length=20000)