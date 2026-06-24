from django import forms
from . models import *

class PatientForm(forms.ModelForm):
    class Meta:
        model=Patient
        fields=['name','phone']
        labels={
            'name':'Enter Name',
            'phone':'Enter Phone'
        }
        widgets={
            'name':forms.TextInput(attrs={'placeholder':'Enter name'}),
            'phone':forms.TextInput(attrs={'placeholder':'Enter Phone Number'})
        }
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        common_class="form-control"
        for field in self.fields.values():
            field.widget.attrs.update({'class':common_class})

class AppointmentForm(forms.ModelForm):
    class Meta:
        model=Appointment
        fields=['doctor','date','time']
        labels={
            'doctor':'select doctor',
            'date':'choose date',
            'time':'Choose time'
        }
        widgets={
            'doctor':forms.Select(),
            'date':forms.DateInput(attrs={'type':'date'}),
            'time':forms.TimeInput(attrs={'type':'time'})
        }
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        common_class="form-control"
        self.fields['doctor'].empty_labels="--select doctor--"
        for field in self.fields.values():
            field.widget.attrs.update({'class':common_class})