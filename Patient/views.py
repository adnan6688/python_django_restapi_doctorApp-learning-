from django.shortcuts import render
from rest_framework.views import APIView
from .serializers import patientSerializer
from rest_framework.response import Response
from .models import Patient
from django.shortcuts import get_object_or_404
# Create your views here.


class PatientView(APIView):

    def post(self , request) : 
        serializer = patientSerializer(data=request.data)

        if(serializer.is_valid()):
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)



    def get(self,request,pk=None):
        if pk:
            patient = get_object_or_404(Patient, id=pk)
            serailzer = patientSerializer(patient)
            return Response(serailzer.data)
        patients = Patient.objects.all()
        serailzer = patientSerializer(patients , many=True)
        return Response(serailzer.data)



    def put(self,request , pk=None):
        patient = get_object_or_404(Patient , id=pk)

        serailzer = patientSerializer(patient,data=request.data)
        if serailzer.is_valid():
            serailzer.save()
            return Response(serailzer.data)
        return Response(serailzer.errors,status=400)