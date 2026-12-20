from django.shortcuts import render

def login_view(request):
    return render(request, 'accounts/login.html')

def logout_view(request):
    return render(request, 'accounts/logout.html')

def register(request):
    return render(request, 'accounts/register.html')

def profile(request):
    return render(request, 'accounts/profile.html')
