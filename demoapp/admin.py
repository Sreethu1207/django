from django.contrib import admin

from demoapp.models import User, ProductDetails


# Register your models here.

class ProductAdmin(admin.ModelAdmin):
    list_display = ('name','contact','address','child_name','child_gender',)

admin.site.register(User,ProductAdmin)

class Abc(admin.ModelAdmin):
    list_display = ('name','image',)

admin.site.register(ProductDetails,Abc)