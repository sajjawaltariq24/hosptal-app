from rest_framework import serializers
from .models import Doctor,Patient,Appiontment,Department,Medicine,Bill

class DepartmentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'

class DoctorSerializers(serializers.ModelSerializer):
    department = DepartmentSerializers(read_only=True)
    department_id = serializers.PrimaryKeyRelatedField(
        queryset = Department.objects.all(),
        source = 'department',
        write_only = True
    )
    class Meta:
        model = Doctor
        fields = ['id', 'name', 'department', 'department_id', 'phone', 'specialization']

class PatientSerializers(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = '__all__'

class AppiontmentSerializers(serializers.ModelSerializer):
    doctor = DoctorSerializers(read_only=True)
    doctor_id = serializers.PrimaryKeyRelatedField(
        queryset = Doctor.objects.all(),
        source = 'doctor',
        write_only = True
    )

    patient = PatientSerializers(read_only = True)
    patient_id = serializers.PrimaryKeyRelatedField(
        queryset = Patient.objects.all(),
        source = 'patient',
        write_only = True
    )
    class Meta:
        model = Appiontment
        fields = ['id','doctor','doctor_id','patient','patient_id','appiontment_date', 'status']

class MedicineSerializers(serializers.ModelSerializer):
    class Meta:
        model = Medicine
        fields = '__all__'

class BillSerializers(serializers.ModelSerializer):
    patient = PatientSerializers(read_only=True)
    patient_id = serializers.PrimaryKeyRelatedField(
        queryset = Patient.objects.all(),
        source = 'patient',
        write_only = True
    )
    medicine = MedicineSerializers(read_only=True)
    medicine_id = serializers.PrimaryKeyRelatedField(
        queryset = Medicine.objects.all(),
        source = 'medicine',
        write_only = True
    )
    class Meta:
        model = Bill
        fiels = ['id','patient','patient_id','medicine','medicine_id','quantity','total_amount']