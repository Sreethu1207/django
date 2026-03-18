from django.http import HttpResponse
from django.shortcuts import render, redirect

from demoapp.form import StudentForm, EmployeeForm, LoginRegister, UserForm
from demoapp.models import Product, Student, Employee


# Create your views here
def fun(request):
    return render(request, 'index.html')


def product_form(request):
    if request.method == 'POST':
        name = request.POST['name']
        price = request.POST['price']
        description = request.POST['description']
        product = Product(name=name, price=price, description=description)
        product.save()
    return render(request, 'form.html')


# CRUD
# create
def std_form(request):
    form = StudentForm()  # class name from form.py
    if request.method == 'POST':  # creating database(add data into the database)
        form = StudentForm(request.POST)
        if form.is_valid():  # form validation
            form.save()
            return redirect('read')
    return render(request, 'student_form.html', {'form': form})


# read
def std_read(request):  #default get method
    data = Student.objects.all()
    return render(request, 'student_read.html', {'data': data})


#update
def std_update(request, id):  # pass id for get corresponding data to upadte
    data = Student.objects.get(id=id)  # get specific id and stored in data
    form = StudentForm(instance=data)  # get a form that have instance of data
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=data)
        if form.is_valid():
            form.save()
            return redirect('read')
    return render(request, 'student_update.html', {'form': form})


# delete
def std_delete(request, id):
    data = Student.objects.get(id=id)
    data.delete()
    return redirect('read')


# employee details

def employee(request):
    emp = EmployeeForm()
    if request.method == 'POST':
        emp = EmployeeForm(request.POST)
        if emp.is_valid():
            emp.save()
            return redirect('emp_view')
    return render(request, 'employee_form.html', {'emp': emp})


def employeeview(request):
    data = Employee.objects.all()
    return render(request, 'employeedetails.html', {'data': data})


def employe_edit(request, id):
    data = Employee.objects.get(id=id)
    emp = EmployeeForm(instance=data)
    if request.method == 'POST':
        emp = EmployeeForm(request.POST, instance=data)
        if emp.is_valid():
            emp.save()
            return redirect('emp_view')
    return render(request, 'employee_update.html', {'emp': emp})


def employee_del(request, id):
    data = Employee.objects.get(id=id)
    data.delete()
    return redirect('emp_view')


def userReg(request):
    login_form=LoginRegister()
    user_form=UserForm()
    if request.method=='POST':
        login_form=LoginRegister(request.POST)
        user_form=UserForm(request.POST)
        if login_form.is_valid() and user_form.is_valid():
            login_form.save()
            user_form.save()
            return redirect('register')
    return render(request,'userRegister.html',{'login_form':login_form,'user_form':user_form})
