from django.shortcuts import render
from rest_framework.views import APIView
from .serializers import patientSerializer
from rest_framework.response import Response
from .models import Patient
# Create your views here.


class PatientView(APIView):

    def post(self , request) : 

        # print(request.data)
        # ckPatient = Patient.objects.get(name=request.data['name'])

        # if ckPatient : 
        #     return Response({"message" : "This Doctor alreaqdy exits"})
        serializer = patientSerializer(data=request.data)

        if(serializer.is_valid()):
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)


    def get(self,request):
        patients = Patient.objects.all()
        serializer = patientSerializer(patients , many=True)
        return Response(serializer.data)

    