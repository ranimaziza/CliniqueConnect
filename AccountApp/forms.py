# forms.form ou bien  forms.model.form 

from django import forms
from .models import Doctor, Patient, Speciality

class DoctorForm (forms.ModelForm):
    class Meta:
        model = Doctor
        fields =('username','license_number','first_name','last_name','phone','specialities')
        #fields='__all__'  exclude=


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ('username', 'first_name', 'last_name', 'phone', 'cin', 'DOB')
        widgets = {'DOB': forms.DateInput(attrs={'type': 'date'})}


class SpecialityForm(forms.ModelForm):
    class Meta:
        model = Speciality
        fields = ('name',)