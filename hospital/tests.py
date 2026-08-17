import json
from datetime import date,timedelta
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from .models import Appointment,AuditEvent,Patient

class CareFlowTests(TestCase):
    def setUp(self):
        self.user=get_user_model().objects.create_user("doctor",password="testpass123")
        self.patient=Patient.objects.create(name="Asha Rao",phone="9876543210",date_of_birth=date(1990,1,1))
        self.client.login(username="doctor",password="testpass123")
    def test_dashboard_requires_login(self):
        self.client.logout();self.assertEqual(self.client.get(reverse("dashboard")).status_code,302)
    def test_patient_creation_is_audited(self):
        response=self.client.post(reverse("patient-create"),{"name":"Ravi Kumar","phone":"9876543211","date_of_birth":"1988-04-12","blood_group":"O+","emergency_contact":""})
        self.assertEqual(response.status_code,302);self.assertTrue(AuditEvent.objects.filter(action="patient.created").exists())
    def test_assistant_escalates_emergencies(self):
        response=self.client.post(reverse("assistant"),json.dumps({"question":"I have chest pain emergency"}),content_type="application/json")
        self.assertContains(response,"emergency services")
    def test_unique_clinician_slot(self):
        start=timezone.now()+timedelta(days=1);Appointment.objects.create(patient=self.patient,clinician=self.user,starts_at=start,reason="Review")
        with self.assertRaises(Exception): Appointment.objects.create(patient=self.patient,clinician=self.user,starts_at=start,reason="Conflict")
