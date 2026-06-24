from django.shortcuts import *
from django.contrib import messages
from . models import *
from . forms import *
# Create your views here.
def AddPatient(request):
    if request.method=="POST":
        form=PatientForm(request.POST)
        if form.is_valid():
            patient=form.save()
            request.session['patient_id']=patient.id
            return redirect("appointment")
    else:
        form=PatientForm()
    return render(request,"PatientAdd.html",{'form':form})
def BookAppointment(request):
    patient_id = request.session.get('patient_id')
    if not patient_id:
        messages.warning(request, "register patient first")
        return redirect("patientadd") 
    
    patient = get_object_or_404(Patient, id=patient_id)
    
    if request.method == "POST":
        form = AppointmentForm(request.POST) # This binds the data to the form
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = patient

            if Appointment.objects.filter(
                doctor=appointment.doctor,
                date=appointment.date,
                time=appointment.time).exists():
                messages.error(request, "This time slot is already taken")
               
            else:
             appointment.save()
             return redirect("appointmentlist")
    else:
        form = AppointmentForm() # Empty form for GET requests
        
    return render(request, "AppointmentAdd.html", {'form': form})
def AllAppointment(request):
    appointments = Appointment.objects.select_related('doctor').all()
    # Debug: Print the count of appointments to your console
    print(f"DEBUG: Found {appointments.count()} appointments in the database.")
    return render(request, "AllAppointmentList.html", {'appointments': appointments})