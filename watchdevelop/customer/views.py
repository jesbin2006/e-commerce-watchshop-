from django.contrib.auth.decorators import login_required
from django.shortcuts import render,redirect
from django.contrib.auth.models import User 
from django.contrib.auth import authenticate, login ,logout
from django.contrib import messages
from . models import customer
# Create your views here.

@login_required
def sign_out(request):
     logout(request)
     return redirect('home')

def login_page(request):
     if request.method=='POST':
          username=request.POST.get('username')
          password=request.POST.get('password')
          user=authenticate(request,username=username,password=password)
          
          if user is None:
               messages.error(request, "Invalid Username or Password")
               return redirect('login')
          else:
                login(request,user)
                return redirect('home')
          
     return render(request,'login.html')

def reg(request):

    try:

        if request.method == 'POST':

            username = request.POST.get('username')
            password = request.POST.get('password')
            email = request.POST.get('email')
            phone = request.POST.get('phone')
            address = request.POST.get('address')

            user = User.objects.create_user(
                username=username,
                password=password,
                email=email
            )
            Customers = customer.objects.create(
                 user=user,
                 name=username,
                 phone=phone,
                 address=address

            )
            messages.success(request,'Account Created')

            return redirect('home')

    except Exception as e:


        messages.error(request,'invalid username is exsite')

    return render(request,'registration.html')