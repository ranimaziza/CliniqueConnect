from django.db import models
from django.core.validators import MinValueValidator
from django.core.validators import MaxValueValidator
from AccountApp.models import Doctor, Patient
# Create your models here.

class Appointment(models.Model) :
    reason=models.TextField()
    prescription=models.FileField(upload_to='prescription/', blank=True,null=True)
    status = models.CharField(
    max_length=20,
    choices=[
        ('pe', 'Pending'),
        ('co', 'Confirmed'),
        ('ca', 'Canceled')
    ],
    default='pe'
    )
    duration=models.IntegerField(default=30 ,validators=[MinValueValidator(15,"Duration must be at least 15 minutes"),MaxValueValidator(120,"Duration must be at most 120 minutes ")])
    appointment_date=models.DateTimeField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    doctor = models.ForeignKey(
    Doctor,
    on_delete=models.CASCADE,
    related_name='appointments'
    )

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='appointments'
    )