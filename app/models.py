from django.db import models

# Create your models here.
class Department(models.Model):
    name = models.CharField(max_length=30)

    def __str__(self):
        return self.name

class Employee(models.Model):
    name = models.CharField(max_length=100)
    salary = models.IntegerField()
    teleworking = models.BooleanField(default = False)
    department = models.ForeignKey(Department, on_delete = models.CASCADE)

    def __str__(self):
        return self.name + ' - Salary: ' + str(self.salary) + ' - Department: ' + self.department.name + ' - Teleworking: ' + ('Yes' if self.teleworking else 'No')