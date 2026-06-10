from django.contrib import admin
from .models import Appoinment

# Register your models here.

class AppoinmentModelAdmin(admin.ModelAdmin):

    list_display = ['patient_name','doctor_name','status' , 'date' , 'time']


    def patient_name(self, obj):
        return f"{obj.patient.name}"

    def doctor_name(self,obj):
        return f"{obj.doctor.name}"

admin.site.register(Appoinment , AppoinmentModelAdmin)