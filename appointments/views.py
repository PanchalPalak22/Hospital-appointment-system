from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Doctor, Patient, Appointment
from .models import Prescription



@login_required
def doctor_list_view(request):
    doctors = Doctor.objects.all()
    return render(request, 'appointments/doctor_list.html', {'doctors': doctors})


@login_required
def book_appointment_view(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    patient = Patient.objects.get(user=request.user)

    if request.method == 'POST':
        date = request.POST['date']
        time_slot = request.POST['time_slot']

        # Double-booking check
        already_booked = Appointment.objects.filter(
            doctor=doctor, date=date, time_slot=time_slot
        ).exists()

        if already_booked:
            messages.error(request, 'This slot is already booked. Please choose another time.')
            return redirect('book_appointment', doctor_id=doctor.id)

        Appointment.objects.create(
            doctor=doctor,
            patient=patient,
            date=date,
            time_slot=time_slot,
            status='pending'
        )
        messages.success(request, 'Appointment booked successfully!')
        return redirect('my_appointments')

    return render(request, 'appointments/book_appointment.html', {'doctor': doctor})


@login_required
def my_appointments_view(request):
    profile_role = request.user.profile.role

    if profile_role == 'patient':
        patient = Patient.objects.get(user=request.user)
        appointments = Appointment.objects.filter(patient=patient).order_by('-date')
    else:
        doctor = Doctor.objects.get(user=request.user)
        appointments = Appointment.objects.filter(doctor=doctor).order_by('-date')

    return render(request, 'appointments/my_appointments.html', {'appointments': appointments})



@login_required
def add_prescription_view(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)

    if appointment.doctor.user != request.user:
        messages.error(request, 'Aapko iski permission nahi hai.')
        return redirect('my_appointments')

    if request.method == 'POST':
        medicines = request.POST['medicines']
        notes = request.POST['notes']

        Prescription.objects.update_or_create(
            appointment=appointment,
            defaults={'medicines': medicines, 'notes': notes}
        )
        appointment.status = 'completed'
        appointment.save()

        messages.success(request, 'Prescription saved and appointment marked completed.')
        return redirect('my_appointments')

    return render(request, 'appointments/add_prescription.html', {'appointment': appointment})

