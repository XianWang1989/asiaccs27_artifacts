# models.py
from django.contrib.auth.models import User
from django.db import models

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    user_type = models.CharField(max_length=20, choices=[('client', 'Client'), ('architect', 'Architect')])
    business_name = models.CharField(max_length=255, blank=True)
