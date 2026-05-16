from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('',views.login_page,name='login'),
    path('registration',views.reg,name='reg'),
    path('logout',views.sign_out,name='signoff')
    
]
