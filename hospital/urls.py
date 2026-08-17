from django.urls import path
from . import views
urlpatterns=[path("",views.dashboard,name="dashboard"),path("patients/new/",views.patient_create,name="patient-create"),path("appointments/new/",views.appointment_create,name="appointment-create"),path("api/assistant/",views.assistant,name="assistant")]
