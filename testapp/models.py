from django.db import models

# Create your models here.
class Student(models.Model):
    cin = models.CharField(max_length=8,unique=True)
    first_name=models.CharField(max_length=30)
    last_name=models.CharField(max_length=30)
    DOB=models.DateField()
    level = models.IntegerField(choices=[(1,'1A'), (2,'2A'), (3,'3A')], default=1)
    email= models.EmailField(unique=True)
    adress= models.CharField(max_length=100,blank=True)

    def __str__(self):
        return f"{self.first_name}{self.last_name} -{self.cin}"