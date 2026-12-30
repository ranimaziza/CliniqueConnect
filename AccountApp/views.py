
# Create your views here.
from django.shortcuts import render , redirect
from .models import Doctor
from .models import Patient
from django.views.generic import ListView,DetailView,CreateView
from .forms import DoctorForm
from .forms import DoctorForm, PatientForm, SpecialityForm, InscriptionPatientForm
from .models import Speciality

class DoctorCreateView(CreateView): 
    model=Doctor
    template_name='doctors/doctor_form.html'
    #fields =('license_number','first_name','last_name','phone') ou bien forms 
    form_class = DoctorForm
    success_url="account:listDoctors"

def doctor_details(request,id):
    doctor=Doctor.objects.all()
    doctor=Doctor.objects.get(id=id)
    #SELECT * FROM Doctor WHERE id=id
    return render(request, "doctors/doctor_details.html", {'doctor':doctor}) 



class DoctorDetailsView(DetailView):
    model=Doctor
    template_name='doctors/doctor_details.html'
    context_object_name='doctor'

#oblig 
def doctors_list(request): 
    listdocs=Doctor.objects.all() 
    #SELECT * FROM Doctor orm
    return render(request, "doctors/doctors.html", {'listDoct':listdocs})


class DoctorListView(ListView):
    model=Doctor
    template_name='doctors/doctors.html'
    context_object_name='listDoct'


def patient_list(request): 
    listP=Patient.objects.all() 
    #SELECT * FROM Doctor orm
    return render(request, "patients/patients.html", {'listPatient':listP})

class DoctorListView(ListView):
    model=Doctor
    template_name='patients/patients.html'
    context_object_name='listPatient'


def doctor_create(request):
    form = DoctorForm()
    if request.method == 'POST':
        form = DoctorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('account:doctors_list')
    return render(request, "doctors/doctor_form.html", {'form': form})

def doctor_update(request, id):
    doctor = Doctor.objects.get(id=id)
    form = DoctorForm(instance=doctor)
    if request.method == 'POST':
        form = DoctorForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            return redirect('account:doctors_list')
    return render(request, "doctors/doctor_form.html", {'form': form})

def doctor_delete(request, id):
    doctor = Doctor.objects.get(id=id)
    doctor.delete()
    return redirect('account:doctors_list')


def patient_details(request, id):
    patient = Patient.objects.get(id=id)
    return render(request, "patients/patient_details.html", {'patient': patient})

def patient_create(request):
    form = PatientForm()
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('account:Patient_list')
    return render(request, "form.html", {'form': form})

def patient_update(request, id):
    patient = Patient.objects.get(id=id)
    form = PatientForm(instance=patient)
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            return redirect('account:Patient_list')
    return render(request, "form.html", {'form': form})

def patient_delete(request, id):
    patient = Patient.objects.get(id=id)
    patient.delete()
    return redirect('account:Patient_list')


def speciality_list(request):
    listSpec = Speciality.objects.all()
    return render(request, "specialities/specialities.html", {'listSpec': listSpec})

def speciality_create(request):
    form = SpecialityForm()
    if request.method == 'POST':
        form = SpecialityForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('account:speciality_list')
    return render(request, "form.html", {'form': form})

def speciality_update(request, id):
    speciality = Speciality.objects.get(id=id)
    form = SpecialityForm(instance=speciality)
    if request.method == 'POST':
        form = SpecialityForm(request.POST, instance=speciality)
        if form.is_valid():
            form.save()
            return redirect('account:speciality_list')
    return render(request, "form.html", {'form': form})

def speciality_delete(request, id):
    speciality = Speciality.objects.get(id=id)
    speciality.delete()
    return redirect('account:speciality_list')


def inscription(request):
    if request.user.is_authenticated:
        return redirect('account:doctors_list')
    if request.method == 'POST' :
        form = InscriptionPatientForm(request.POST)
        if form.is_valid():
            patient = form.save();
            login(request, patient.user_ptr)
            return redirect('account:doctors_list')
    else:
        form = InscriptionPatientForm()
    return render (request, 'register.html',{'form': form})