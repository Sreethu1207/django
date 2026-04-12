from django.contrib.auth import authenticate, login
from django.core.checks import messages
from django.http import HttpResponse
from django.shortcuts import render, redirect

from demoapp.form import StudentForm, EmployeeForm, LoginRegister, UserForm, ProductImage
from demoapp.models import Product, Student, Employee, ProductDetails


# Create your views here
def fun(request):
    return render(request, 'index.html')


def product_form(request):  # creating function by passing id of form elements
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
    login_form = LoginRegister()
    user_form = UserForm()
    if request.method == 'POST':
        login_form = LoginRegister(request.POST)
        user_form = UserForm(request.POST)
        if login_form.is_valid() and user_form.is_valid():
            user = login_form.save(commit=False)
            user.is_user = True
            user.save()
            c = user_form.save(commit=False)
            c.user = user
            c.save()
            return redirect('register')
    return render(request, 'userRegister.html', {'login_form': login_form, 'user_form': user_form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('uname')
        password = request.POST.get('pass')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_staff:
                return redirect('admin_home')
            elif user.is_user:
                return redirect('user_home')
        else:
            messages.info(request, 'invalid credentials')
    return render(request, 'login.html')


def admin_home(request):
    return render(request, 'index.html')


def user_home(request):
    return render(request, 'index.html')


def product_img(request):
    form =ProductImage()
    if request.method == 'POST':
        form =ProductImage(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('product_view')
    return render(request, 'product_img.html', {'form': form})


def product_view(request):
    data = ProductDetails.objects.all()
    return render(request, 'product_view.html', {'data': data})

def product_del(request, id):
    data = ProductDetails.objects.get(id=id)
    data.delete()
    return redirect('product_view')
