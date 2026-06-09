from django.contrib import admin
from .models import Doctor
# Register your models here.

class DoctorModelAdmin(admin.ModelAdmin):

    list_display = ('name', 'specialization' , 'fee')

admin.site.register(Doctor,DoctorModelAdmin)