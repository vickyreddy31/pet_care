from django.shortcuts import render,redirect,get_object_or_404
from .models import Pet
from django.contrib.auth.models import User

from django.shortcuts import render, redirect
from .models import UserRegister
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required(login_url='loginurl')
def insertpet(request):
    if request.method=='GET':
        return render(request,'insert.html')
    if request.method == "POST":
        name = request.POST.get('name')
        breed = request.POST.get('breed')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        owner_name = request.POST.get('owner_name')
        Pet.objects.create(
            name=name,
            breed=breed,
            age=int(age),   
            gender=gender,
            owner_name=owner_name
        )

    return redirect('selecturl')

@login_required(login_url='loginurl')
def selectpet(request):
    pets = Pet.objects.all()  
    return render(request, 'select.html', {'pets': pets})

@login_required(login_url='loginurl')
def update(request, id):
    pet = get_object_or_404(Pet, id=id)

    if request.method == "POST":
        pet.name = request.POST.get('name')
        pet.breed = request.POST.get('breed')
        pet.age = int(request.POST.get('age'))
        pet.gender = request.POST.get('gender')
        pet.owner_name = request.POST.get('owner_name')

        pet.save()  

        return redirect('selecturl')

    return render(request, 'update.html', {'pet': pet})

@login_required(login_url='loginurl')
def delete(request, id):
    pet = get_object_or_404(Pet, id=id)

    if request.method == "POST":
        pet.delete()   
        return redirect('selecturl')

    return render(request, 'delete.html', {'pet': pet})

@login_required(login_url='loginurl')
def home(request):
    return render(request, 'home.html')






# REGISTER
def registerpage(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            return render(request, "register.html", {"error": "Username already exists"})

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()

        return redirect("loginurl")

    return render(request, "register.html")


# LOGIN
def loginpage(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            return render(request, "login.html", {"error": "Invalid credentials"})

    return render(request, "login.html")


# LOGOUT
def logoutpage(request):
    logout(request)
    return redirect("loginurl")

from django.contrib.auth import logout
from django.shortcuts import redirect

def logoutpage(request):
    logout(request)
    return redirect('loginurl')