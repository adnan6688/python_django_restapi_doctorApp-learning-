from django.shortcuts import render
from rest_framework.views import APIView
from .serializers import DoctorSerializer
from rest_framework.response import Response
from .models import Doctor



# Create your views here.
class DoctorList(APIView):


    def get(self,request):
        doctor = Doctor.objects.all() #doctor model theke sob object niye asci

        serializer = DoctorSerializer(doctor,many=True) #json a convert korlam serializer ar moaddome

        return Response(serializer.data) #django_rest_framework ar maddome send kore dilam



    def post(self,request):

        #front end theke data gula k niye zod ar kase send korlam  sob thik ase kina

        serializer = DoctorSerializer(data=request.data)

        #jodi sob thik thake
        if(serializer.is_valid()):
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)



    def get(self , request , pk=None) : 
        if pk : 
            doctor = Doctor.objects.get(id=pk)
            serializer = DoctorSerializer(doctor)
            return Response(serializer.data)

        doctors = Doctor.objects.all()
        serializer = DoctorSerializer(doctors , many=True)
        return Response(serializer.data)


    def put(self , request , pk) :

        doctor = Doctor.objects.get(id=pk)
        serializer = DoctorSerializer(doctor, data=request.data)

        if(serializer.is_valid()):
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)


    def delete(self,request , pk):

        doctor = Doctor.objects.get(id=pk)
        doctor.delete()
        return  Response({"message" : "Deleted successfully!"})

 
    