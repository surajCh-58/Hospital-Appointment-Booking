from django.contrib import admin
from . models import *
# Register your models here.
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display=('id','name','speciality')

    search_fields=('name',)
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display=('id','name','phone')
    search_fields=('name',)
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display=('id','doctor','patient','date','time')
    search_fields=('name',)