from django.db import models
from  Patient.models import Patient
from doctors.models import Doctor
# Create your models here.


class Appoinment(models.Model):

    patient = models.ForeignKey(Patient,on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor , on_delete=models.CASCADE)


    date  = models.DateField()
    time = models.TimeField()

    status = models.CharField(max_length=20, default="pending")


    def __str__(self):
        return f"{self.patient.name} -> {self.doctor.name}"