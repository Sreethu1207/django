from . import views
from django.urls import path

urlpatterns = [
   path('',views.fun,name='demo1'),
   path('demo',views.product_form,name='add'),
   path('studentform',views.std_form,name='form'),   # std_form function name from view.py
   path('studentread',views.std_read,name='read'),
   path('studentedit/<int:id>/',views.std_update,name='edit'),    # url of update corresponding id
   path('studentdelete/<int:id>/',views.std_delete,name='s_delete'),
   path('employeeform',views.employee,name='emp_add'),
   path('employeeview',views.employeeview,name='emp_view'),
   path('employeedit/<int:id>/',views.employe_edit,name='emp_edit'),
   path('employeedel/<int:id>/',views.employee_del,name='emp_del'),
   path('register',views.userReg,name='register')

]
