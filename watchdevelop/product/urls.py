from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('', views.index,name='home'),
    path('product_list',views.product_page,name='product'),
    path('product',views.product_list,name='pro_list'),
    path('product_cart/<pk>',views.cart_page,name='ca'),
    path('about',views.about,name='about'),
    path('contact',views.contact,name='contact'),
    

    
]
