from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Appoinment
from .serializers import AppoinmentSerializer


class AppoinmentView(APIView):

    def get(self, request, pk=None):
        if pk :       
            appointments = Appoinment.objects.get(id=pk)
            serializer = AppoinmentSerializer(appointments)
            return Response(serializer.data)


        appointments = Appoinment.objects.all()
        serializer = AppoinmentSerializer(appointments, many=True)

        return Response(serializer.data)

    def post(self, request):
        serializer = AppoinmentSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)

    def put(self, request, pk):
        appointment = get_object_or_404(Appoinment, id=pk)

        serializer = AppoinmentSerializer(
            appointment,
            data=request.data
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)



    def delete(self, request, pk):
        appointment = get_object_or_404(Appoinment, id=pk)

        appointment.delete()

        return Response(
            {
                "message": "Deleted Successfully"
            }
        )