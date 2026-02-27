from django.urls import path 
from . import views 

app_name = "highschool" 

urlpatterns = [ 
    path("enroll/", views.enroll, name="enroll"), 
]