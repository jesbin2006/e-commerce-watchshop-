from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [

   path('cart',views.cart,name='cart_shower'),
   path('add_to_cart',views.cart_items,name='add_to_cart'),
   path('delect_item/<int:pk>',views.delect,name='delect_items')

]