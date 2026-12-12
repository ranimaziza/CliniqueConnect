from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator,MinLengthValidator
from django.core.exceptions import ValidationError
from django.utils import timezone

phoneValidator=RegexValidator(r'^\d{8}$', message="Pone must be exactly 8digits ")
def speciality_name_validator(value):
    if value != value.capitalize():
        raise ValidationError(
            "Speciality name must start with a capital letter."
        )

def speciality_dateNaissance_validator(value):
    #if value >= timezone.now().date() :
    if  value >= timezone.localdate():
        raise ValidationError("Date of birth must be in the past .")

# Create your models here.

class Speciality(models.Model):
    name=models.CharField(max_length=80,unique=True , validators=[speciality_name_validator])
    class Meta:
        verbose_name='Speciality'
        verbose_name_plural='Specialities'
        ordering=['name']

    def __str__(self):
        return self.name


class User (AbstractUser):
    pass
    phone=models.CharField(max_length=8,blank=True , null=True)

class Doctor (User):
    license_number=models.CharField(max_length=20)
    specialities=models.ManyToManyField(Speciality, related_name='doctors')
    class Meta:
        verbose_name='Doctor'
        verbose_name_plural='Doctors'


class Patient(User):
    cin = models.CharField(
        max_length=8,
        unique=True,
        validators=[
            MinLengthValidator(8, message="CIN must contain 8 characters!"),
            RegexValidator(
                r'^\d{8}$',
                message="CIN must consist of exactly 8 digits"
            )
        ]
    )

    DOB = models.DateField(
        validators=[speciality_dateNaissance_validator]
    )

    class Meta:
        verbose_name='Patient'
        verbose_name_plural='Patients'


