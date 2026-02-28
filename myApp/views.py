from django.shortcuts import render, redirect
from django.contrib.auth import login,logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import check_password
from django.contrib import messages
from .models import *
from .forms import *
# Create your views here.

@login_required
def homePage(request):
    return render(request, "master/home.html")


def signupPage(request):
    form_data=SignupForm()
    if request.method=="POST":
        form_data=SignupForm(request.POST, request.FILES)
        if form_data.is_valid():
            form_data.save()
            return redirect('login')
    return render(request, 'auth/signup.html',{'form_data':form_data})

def loginPage(request):
    form_data=loginForm
    if request.method=="POST":
        form_data=loginForm(request, request.POST)
        if form_data.is_valid():
            user=form_data.get_user()
            login(request, user)
            return redirect('home')
    return render(request, 'auth/login.html',{'form_data':form_data})

def logoutPage(request):
    logout(request)
    return redirect('login')
@login_required
def changepassword(request):
    current_user=request.user
    if request.method=="POST":
        current_password=request.POST.get('current_password')
        new_password=request.POST.get('new_password')
        confirm_password=request.POST.get('confirm_password')

        # print(current_user, current_password, new_password, confirm_password)

        if check_password(current_password, current_user.password):
            if new_password==confirm_password:
                current_user.set_password(new_password)
                current_user.save()
                # print('user', current_user)
                update_session_auth_hash(request, current_user)
                messages.success(request, "Succesfully Update Password")
                return redirect('home')
            messages.warning(request, "Both password didnt Match")
            return redirect('changepassword')
        messages.warning(request, "invalid Current Password")
        return redirect('changepassword')
    return render(request, 'auth/changepassword.html')