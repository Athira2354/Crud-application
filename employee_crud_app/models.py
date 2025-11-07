from django.db import models


# Create your models here.
class Employee(models.Model):
    GENDER_CHOICES=[
        ('M', 'Male'),
        ('F','Female'),
        ('O','Other'),
    ]
    EmployeeID=models.AutoField(primary_key=True)
    Name=models.CharField(max_length=100,unique=True)
    Photo =models.ImageField(upload_to='employee_photo/',null=True,blank=True)
    EmailId=models.EmailField(max_length=100,unique=True)
    PhoneNumber=models.CharField(max_length=10,unique=True)
    Address=models.CharField(max_length=200)
    Gender=models.CharField(max_length=10,choices=GENDER_CHOICES)
    Designation=models.CharField(max_length=100)
    Salary=models.DecimalField(max_digits=10,decimal_places=2)
    Date_of_Joining=models.DateField()
    Remarks=models.CharField(max_length=300,null=True,blank=True)


    def __str__(self):
        return self.Name

    class Meta:
        db_table='Employee'

