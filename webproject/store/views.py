from django.shortcuts import render, redirect
from store.models import Customer
from django.contrib.auth.models import User
from django.contrib import messages
from decimal import Decimal
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# Create your views here.

def registerUser(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")

        # print("USERNAME: ", username)

        #Check if username already exists
        if User.objects.filter(username=username).exists():
            return render(request, 'store/register.html', {'error' : "Username already registered!"})

        #Create username and password only
        user = User.objects.create_user(username=username, password=password)

        #create customer with contact and email
        # model_field = value from views or forms
        Customer.objects.create(user=user, name=name, phone=phone, email_id=email)
        return redirect('login_view')
    
    return render(request, 'store/register.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        #authenticate user
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            #Redirect to home/dashboard after logging in
            return redirect('customer_dashboard')
        else:
            return render(request, 'store/loginForm.html', {'error' : "Invalid username or password"})

    return render(request, 'store/loginForm.html')

@login_required
def customer_dashboard(request):
    customer = Customer.objects.filter(user=request.user).first()
    return render(request, 'store/customer_dashboard.html', {'customer': customer})

def logout_view(request):
    logout(request) #this clears session
    return redirect('login_view') #redirect back to login page