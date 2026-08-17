from django.conf import settings
from django.core.validators import RegexValidator
from django.db import models

class Patient(models.Model):
    name=models.CharField(max_length=120)
    phone=models.CharField(max_length=15,validators=[RegexValidator(r"^\+?[0-9]{10,15}$")])
    date_of_birth=models.DateField()
    blood_group=models.CharField(max_length=3,blank=True)
    emergency_contact=models.CharField(max_length=15,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name

class Appointment(models.Model):
    class Status(models.TextChoices): SCHEDULED="scheduled","Scheduled";CHECKED_IN="checked_in","Checked in";COMPLETED="completed","Completed";CANCELLED="cancelled","Cancelled"
    patient=models.ForeignKey(Patient,on_delete=models.PROTECT,related_name="appointments")
    clinician=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
    starts_at=models.DateTimeField()
    reason=models.CharField(max_length=240)
    status=models.CharField(max_length=20,choices=Status,default=Status.SCHEDULED)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=["starts_at"];constraints=[models.UniqueConstraint(fields=["clinician","starts_at"],name="unique_clinician_slot")]

class AuditEvent(models.Model):
    actor=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.SET_NULL,null=True)
    action=models.CharField(max_length=80);entity=models.CharField(max_length=80);entity_id=models.CharField(max_length=40)
    occurred_at=models.DateTimeField(auto_now_add=True)
