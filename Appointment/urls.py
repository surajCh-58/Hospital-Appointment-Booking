from django.urls import path
from . import views
urlpatterns = [
    path('addpatient',views.AddPatient,name="patientadd"),
    path('bookappointment',views.BookAppointment,name="appointment"),
    path('allappointment',views.AllAppointment,name="appointmentlist")
]
