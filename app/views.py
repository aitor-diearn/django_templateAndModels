from django.shortcuts import render
from .models import Department, Employee
from django.db.models import Sum

# Create your views here.
def index(request):
    return render(request, 'index.html')

def showDepartments(request):

    # Get departments
    departments = Department.objects.all()

    # Get employees data for each department
    for department in departments:
        employees = Employee.objects.filter(department_id = department.id)
        department.countEmployees = employees.count()
        department.teleworkers = employees.filter(teleworking = True).count()
        department.expenses = employees.aggregate(Sum('salary'))

    # Show view
    return render(request, 'showDepartments.html', {
        'departments': departments
    })

def showEmployees(request):

    # Get employees
    employees = Employee.objects.all().order_by('department_id', '-salary')

    # Show view
    return render(request, 'showEmployees.html', {
        'employees': employees
    })