from django.urls import path
from .views import *

urlpatterns=[
    path("",index,name="index"),
    path("reservation/",reservation,name="reservation"),
    path("ok/", ok, name="ok")
]