from django.shortcuts import render,redirect
from  . models import products

from django.core.paginator import Paginator

def index(request):
    product=products.objects.order_by('-priority')[:6]
    context={
         'items':product   
    }
    return render(request,'main_page_content.html',context)


def product_page(request):
     
     return render(request,'product_details.html')

def product_list(request):
     page=1
     if request.GET:
          page=request.GET.get('page',1)
     product_obj=products.objects.all()
     product_paginator=Paginator(product_obj,3)
     product_obj=product_paginator.get_page(page)

     context={
          'products':product_obj
     }
     return render(request,'shop.html',context)

def about(request):
     return render(request,'about.html')

def contact(request):
     return render(request,'contact.html')

def cart_page(request,pk):
     product=products.objects.get(pk=pk)
     context={
          'product':product
     }
     return render(request,'watchcart.html',context)

