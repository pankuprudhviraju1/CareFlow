from django import forms
from .models import Appointment,Patient
class PatientForm(forms.ModelForm):
    class Meta: model=Patient;fields=["name","phone","date_of_birth","blood_group","emergency_contact"];widgets={"date_of_birth":forms.DateInput(attrs={"type":"date"})}
class AppointmentForm(forms.ModelForm):
    class Meta: model=Appointment;fields=["patient","clinician","starts_at","reason"];widgets={"starts_at":forms.DateTimeInput(attrs={"type":"datetime-local"})}
