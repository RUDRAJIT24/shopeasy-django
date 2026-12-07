from django.shortcuts import render
from .models import Product

def product_list(request):
    data = Product.objects.all() 

    return render(
        request, 
        "products/product_list.html",
        {"products": data}
    )