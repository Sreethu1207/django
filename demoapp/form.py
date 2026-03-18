from django import forms
from django.contrib.auth.forms import UserCreationForm

from demoapp.models import Student, Employee, Login, User


class StudentForm(forms.ModelForm):
    class Meta:
        model=Student
        fields='__all__'


class EmployeeForm(forms.ModelForm):
    class Meta:
        model=Employee
        fields='__all__'

# authentication registration form


class LoginRegister(UserCreationForm):
    class Meta:
        model=Login
        fields=('username','password')


class UserForm(forms.ModelForm):
    class Meta:
        model=User
        fields=('name','contact','address')




