from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
# Create your views here.

def login_(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        u=authenticate(username=username,password=password)
        if u:
            login(request,u)
            return redirect('home')
        else:
            return render(request,'login_.html',{'status':True})
    return render(request,'login_.html')

def register(request):
    if request.method=='POST':
        first_name=request.POST['firstname']
        last_name=request.POST['lastname']
        email=request.POST['email']
        password=request.POST['password']
        username=request.POST['username']
        print(first_name,last_name,email,username,password)
        
        try:
            u=User.objects.get(username=username)
            return render(request,'register.html',{'status':True})
        except:
            u=User.objects.create(
                first_name=first_name,
                last_name=last_name,
                email=email,
                username=username,
            )
            u.set_password(password)
            u.save()
            return redirect('login_')
    return render(request,'register.html')

def logout_(request):
    logout(request)
    return redirect('login_')