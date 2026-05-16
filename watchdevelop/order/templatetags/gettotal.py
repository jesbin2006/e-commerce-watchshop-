from django import template

register=template.Library()

@register.simple_tag(name="gettotal")

def gettotal(Cart_obj):
   total=0
   for item in Cart_obj.added_items.all():
      total+=item.quantity*item.product.price
   return total     