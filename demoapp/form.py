from django import forms
from django.contrib.auth.forms import UserCreationForm

from demoapp.models import Student, Employee, Login, User, ProductDetails


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'


# authentication registration form


class LoginRegister(UserCreationForm):
    username = forms.CharField()
    password1 = forms.CharField(label='password', widget=forms.PasswordInput, )
    password2 = forms.CharField(label='confirm password', widget=forms.PasswordInput, )

    class Meta:
        model = Login
        fields = ('username', 'password1','password2')


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields ='__all__'

class ProductImage(forms.ModelForm):
    class Meta:
        model=ProductDetails
        fields='__all__'