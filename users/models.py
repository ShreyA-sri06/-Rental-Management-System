from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = [
        ('owner', 'Owner'),
        ('user', 'User'),
    ]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='user')

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    # Additional profile fields
    phone = models.CharField(max_length=20, blank=True, null=True)
    preferred_city = models.CharField(max_length=100, blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    # WARNING: Storing passwords in plain text is a security risk!
    original_password = models.CharField(max_length=128, blank=True, null=True)

    def __str__(self):
        return f"Profile: {self.user.username}"