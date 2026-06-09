




from django.urls import path 
from .views import DoctorList

urlpatterns = [
    path('doctors/<int:pk>/' , DoctorList.as_view()), 
    path('doctors/' , DoctorList.as_view())
]