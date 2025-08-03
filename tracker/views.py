from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import RegisterForm, LoginForm
from .models import Profile

def login_register(request):
    if request.method == 'POST':
        if 'register' in request.POST:
            register_form = RegisterForm(request.POST)
            if register_form.is_valid():
                user = register_form.save()
                Profile.objects.create(user=user, mobile=register_form.cleaned_data['mobile'])
                messages.success(request, 'Registration successful! Please log in.')
                return redirect('login_register')
            else:
                messages.error(request, 'Registration failed. Please check the form.')
        elif 'login' in request.POST:
            login_form = LoginForm(request.POST)
            if login_form.is_valid():
                username = login_form.cleaned_data['username']
                password = login_form.cleaned_data['password']
                user = authenticate(request, username=username, password=password)
                if user:
                    login(request, user)
                    return redirect('dashboard')
                else:
                    messages.error(request, 'Invalid credentials.')
    else:
        register_form = RegisterForm()
        login_form = LoginForm()
    
    return render(request, 'tracker/login_register.html', {
        'register_form': register_form,
        'login_form': login_form
    })