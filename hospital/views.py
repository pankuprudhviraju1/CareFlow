import json
from datetime import timedelta
from django.contrib.auth.decorators import login_required
from django.db.models import Count,Q
from django.http import JsonResponse
from django.shortcuts import redirect,render
from django.utils import timezone
from django.views.decorators.http import require_POST
from .forms import AppointmentForm,PatientForm
from .models import Appointment,AuditEvent,Patient

@login_required
def dashboard(request):
    today=timezone.localdate();appointments=Appointment.objects.select_related("patient","clinician").filter(starts_at__date=today)
    context={"appointments":appointments,"patients":Patient.objects.count(),"today_count":appointments.count(),"completed":appointments.filter(status=Appointment.Status.COMPLETED).count(),"upcoming":Appointment.objects.filter(starts_at__gte=timezone.now()).count()}
    return render(request,"hospital/dashboard.html",context)

@login_required
def patient_create(request):
    form=PatientForm(request.POST or None)
    if request.method=="POST" and form.is_valid():
        patient=form.save();AuditEvent.objects.create(actor=request.user,action="patient.created",entity="Patient",entity_id=patient.pk);return redirect("dashboard")
    return render(request,"hospital/form.html",{"form":form,"title":"Register patient","kicker":"PATIENT INTAKE"})

@login_required
def appointment_create(request):
    form=AppointmentForm(request.POST or None)
    if request.method=="POST" and form.is_valid():
        appointment=form.save();AuditEvent.objects.create(actor=request.user,action="appointment.created",entity="Appointment",entity_id=appointment.pk);return redirect("dashboard")
    return render(request,"hospital/form.html",{"form":form,"title":"Schedule appointment","kicker":"CARE COORDINATION"})

@login_required
@require_POST
def assistant(request):
    question=json.loads(request.body or "{}").get("question","").lower()
    if any(word in question for word in ["emergency","chest pain","can't breathe","bleeding"]): answer="This may be urgent. Call local emergency services immediately; do not wait for an online response."
    elif "appointment" in question: answer="Choose ‘New appointment’ on the dashboard. For rescheduling, contact the front desk with your patient ID."
    elif "report" in question or "result" in question: answer="Reports are released after clinician review. Bring identification or use your authenticated patient portal."
    else: answer="I can help with appointments, reports, visiting hours, and navigation. I cannot diagnose medical conditions."
    AuditEvent.objects.create(actor=request.user,action="assistant.answered",entity="Assistant",entity_id="triage")
    return JsonResponse({"answer":answer,"medicalAdvice":False})
