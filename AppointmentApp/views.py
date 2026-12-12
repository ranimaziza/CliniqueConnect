from django.shortcuts import render , redirect
from django.http import HttpResponse
from .models import Appointment
from .forms import AppointmentForm

# Create your views here.
def welcome(request):
    return HttpResponse("<h1> Welcome to the Appointment app </h1>")
    return render(request,'Appointment/welcome.html')


# ================= CRUD Appointment =================
def appointment_list(request):
    listApp = Appointment.objects.all()
    return render(request, "Appointment/appointment_list.html", {'listApp': listApp})

def appointment_details(request, id):
    appointment = Appointment.objects.get(id=id)
    return render(request, "Appointment/appointment_details.html", {'appointment': appointment})

def appointment_create(request):
    form = AppointmentForm()
    if request.method == 'POST':
        form = AppointmentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('appointment_list')
    return render(request, "form.html", {'form': form})

def appointment_update(request, id):
    appointment = Appointment.objects.get(id=id)
    form = AppointmentForm(instance=appointment)
    if request.method == 'POST':
        form = AppointmentForm(request.POST, request.FILES, instance=appointment)
        if form.is_valid():
            form.save()
            return redirect('appointment_list')
    return render(request, "form.html", {'form': form})

def appointment_delete(request, id):
    appointment = Appointment.objects.get(id=id)
    appointment.delete()
    return redirect('appointment_list')