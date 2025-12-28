from django.shortcuts import render

from .models import Order

# Create your views here.

def home(request):
    return render(request, "base.html")

def order_list(request):
    orders = Order.objects.all
    return render(request, "frilans_orders/order_list.html", context={"orders": orders})

def order_detail(requset, order_id):
    order = Order.objects.filter(id=order_id).filter()
    return render(requset, "frilans_orders/order_detail.html", context={"order": order})