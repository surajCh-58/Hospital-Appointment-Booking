from django.db import models

# Create your models here.
class Doctor(models.Model):
    name=models.CharField()
    speciality=models.CharField()

    def __str__(self):
        return self.name
class Patient(models.Model):
    name=models.CharField()
    phone=models.CharField()

    def __str__(self):
        return self.name
class Appointment(models.Model):
    doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE)
    patient=models.ForeignKey(Patient,on_delete=models.CASCADE)
    date=models.DateField()
    time=models.TimeField()