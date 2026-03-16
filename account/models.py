from django.db import models

# Create your models here.
class Department(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name
    
class Doctor(models.Model):
    name = models.CharField(max_length=20)
    specialization = models.CharField(max_length=20)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name
    
class Patient(models.Model):
    name = models.CharField(max_length=20)
    age = models.IntegerField()
    gender = models.CharField(max_length=15)
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name
    
class Appiontment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    appiontment_date = models.DateField()
    status = models.CharField(max_length=20, default="pending")

    def __str__(self):
        return f" {self.patient} - {self.doctor} "
    

class Medicine(models.Model):
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()

    def __str__(self):
        return self.name
    
class Bill(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    appiontment = models.ForeignKey(Appiontment, on_delete=models.CASCADE)
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    total_amount = models.DecimalField(max_digits=20, decimal_places=2)

    def __str__(self):
        return f"Bill {self.id} - {self.patient}"