from django.urls import path
from .views import *
urlpatterns = [
    path('home/', homePage, name="home" ),
    path('', loginPage, name="login" ),
    path('signup/', signupPage, name="signup" ),
    path('logout/', logoutPage, name="logout" ),
    path('changepassword/', changepassword, name="changepassword" ),
]
