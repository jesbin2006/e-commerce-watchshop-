from django.shortcuts import render, redirect
from . models import order ,orderitems
from product . models import products
from django.contrib.auth.decorators import login_required
@login_required(login_url='login')
def cart(request):
     user=request.user
     customer=user.customer_profile
     cart_obj,created=order.objects.get_or_create(
            owner=customer,
            order_status=order.CART_STAGE
     )
     context={
            'Cart_obj':cart_obj
     }
     
     return render(request,'cart.html',context)

@login_required(login_url='login')  
def cart_items(request):
    if request.POST:
        user=request.user
        customer=user.customer_profile
        quantity=int(request.POST.get('quantity'))
        product_id=request.POST.get('product_id')
        cart_obj,created=order.objects.get_or_create(
            owner=customer,
            order_status=order.CART_STAGE
        )
        Product=products.objects.get(pk=product_id)
        ordered_item,created=orderitems.objects.get_or_create(
            product=Product,
            owner=cart_obj,
           
        )
        if created:
            ordered_item.quantity=quantity
            ordered_item.save()
        else:
            ordered_item.quantity=ordered_item.quantity+quantity
            ordered_item.save()    
    return redirect('cart_shower')

def delect(request,pk):
    items=orderitems.objects.get(pk=pk)
    if items:
        items.delete()
        return redirect('cart_shower')
    
    