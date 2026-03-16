from django.shortcuts import render
from rest_framework import viewsets
from .models import Department,Doctor,Patient,Appiontment,Medicine,Bill
from .serializers import (DepartmentSerializers,DoctorSerializers,
PatientSerializers,AppiontmentSerializers,MedicineSerializers,BillSerializers)

# Create your views here.
class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializers

class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializers

class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializers

class AppionmentViewSet(viewsets.ModelViewSet):
    queryset = Appiontment.objects.all()
    serializer_class = AppiontmentSerializers

class MedicineViewSet(viewsets.ModelViewSet):
    queryset = Medicine.objects.all()
    serializer_class = MedicineSerializers

class BillViewSet(viewsets.ModelViewSet):
    queryset = Bill.objects.all()
    serializer_class = BillSerializers