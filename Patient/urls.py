


from django.urls import path
from .views import PatientView

urlpatterns = [
    path('patients/' , PatientView.as_view()), 
    path('patients/<int:pk>/' , PatientView.as_view())
]