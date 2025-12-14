from django.shortcuts import render, redirect, get_list_or_404, get_object_or_404
from .models import Employee

# Create your views here.
def home(request):
    employees = Employee.objects.all()  # Đổi tên biến
    return render(request, 'home.html', {'employees': employees})


def create_view(request):
    return render(request, 'create.html')


def create_employee(request):
    if request.method == 'POST':
        emp_id = request.POST.get('emp_id')
        emp_name = request.POST.get('emp_name')
        emp_dept = request.POST.get('emp_dept')
        if emp_id and emp_name and emp_dept:
            Employee.objects.create(emp_id=emp_id, emp_name=emp_name, emp_dept=emp_dept)
            return redirect('/')
    return render(request, 'create.html')


def updateview(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    return render(request, 'update.html', {'employee': employee})


def update_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        emp_id = request.POST.get('emp_id')
        emp_name = request.POST.get('emp_name')
        emp_dept = request.POST.get('emp_dept')
        if emp_id and emp_name and emp_dept:
            employee.emp_id = emp_id
            employee.emp_name = emp_name
            employee.emp_dept = emp_dept
            employee.save()
            return redirect('/')
    return render(request, 'update.html', {'employee': employee})


def delete_view(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    return render(request, 'delete.html', {'employee': employee})


def delete_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee.delete()
        return redirect('/')
    return render(request, 'delete.html', {'employee': employee})
