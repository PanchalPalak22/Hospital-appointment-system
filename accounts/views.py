from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Profile
from appointments.models import Doctor, Patient
from django.contrib.auth.decorators import login_required


def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        role = request.POST['role']
        first_name = request.POST['first_name']

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken')
            return redirect('register')

        user = User.objects.create_user(
            username=username, email=email, password=password, first_name=first_name
        )
        Profile.objects.create(user=user, role=role)

        # Role ke hisaab se Doctor/Patient record bhi bana do
        if role == 'patient':
            Patient.objects.create(user=user, age=18)  # age baad me update karwa sakte hain
        elif role == 'doctor':
            Doctor.objects.create(user=user, specialization='General', fees=0, available_days='Mon-Fri')

        messages.success(request, 'Account created! Please login.')
        return redirect('login')

    return render(request, 'account/register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password')
            return redirect('login')

    return render(request, 'account/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


def dashboard_view(request):
    if not request.user.is_authenticated:
        return redirect('login')

    profile = Profile.objects.get(user=request.user)
    return render(request, 'account/dashboard.html', {'profile': profile})

@login_required
def edit_profile_view(request):
    profile = Profile.objects.get(user=request.user)

    if profile.role == 'patient':
        patient = Patient.objects.get(user=request.user)
        if request.method == 'POST':
            request.user.first_name = request.POST['first_name']
            request.user.save()
            patient.age = request.POST['age']
            patient.address = request.POST['address']
            patient.save()
            profile.phone = request.POST['phone']
            profile.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('dashboard')
        return render(request, 'account/edit_profile.html', {'patient': patient, 'profile': profile})

    else:  # doctor
        doctor = Doctor.objects.get(user=request.user)
        if request.method == 'POST':
            request.user.first_name = request.POST['first_name']
            request.user.save()
            doctor.specialization = request.POST['specialization']
            doctor.fees = request.POST['fees']
            doctor.available_days = request.POST['available_days']
            doctor.save()
            profile.phone = request.POST['phone']
            profile.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('dashboard')
        return render(request, 'account/edit_profile.html', {'doctor': doctor, 'profile': profile})

# Create your views here.
