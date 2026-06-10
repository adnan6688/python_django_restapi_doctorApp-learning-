

from django.urls import path 
from .views import AppoinmentView

urlpatterns = [

    path('appoinments/' , AppoinmentView.as_view()), 
    path('appoinments/<int:pk>/' , AppoinmentView.as_view())
]