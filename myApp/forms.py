from django import forms 
from .models import *
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

class SignupForm(UserCreationForm):
    class Meta:
        model=AuthUserModel
        fields=['full_name','username','email','password','password','user_types','image']

class loginForm(AuthenticationForm):
    pass