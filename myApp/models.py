from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class AuthUserModel(AbstractUser):
    USER_TYPES=[
        ('Admin','Admin'),
        ('User','User'),
        ('Hr','Hr'),
        ]
    full_name=models.CharField(max_length=100, null=True)
    user_types=models.CharField(max_length=100, null=True, choices=USER_TYPES)
    image=models.ImageField(null=True, upload_to="pics")

    def __str__(self):
        return self.full_name