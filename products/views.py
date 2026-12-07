from django.shortcuts import render
from .models import Product
from django.http.response import Http404
from django.urls import reverse

temp_data = [
    {"id": 1, "name": "Pen", "price": 23.45, "stock": 34},
    {"id": 2, "name": "Pencil", "price": 34.45, "stock": 5},
    {"id": 3, "name": "Bottle", "price": 200, "stock": 20},
    {"id": 4, "name": "Cards", "price": 40.7, "stock": 50},
    {"id": 5, "name": "Paper", "price": 76, "stock": 60},
    {"id": 6, "name": "Foil", "price": 45, "stock": 12},
    {"id": 7, "name": "Tape", "price": 5, "stock": 10},
    {"id": 8, "name": "Erasers", "price": 6, "stock": 30},
    {"id": 9, "name": "Rulers", "price": 10, "stock": 35},
]

def product_list(request):
    # data = Product.objects.all() 

    url = reverse("product_details", kwargs={"pk": 7})
    print(url)

    return render(
        request, 
        "products/product_list.html",
        {"products": temp_data}
    )

def product_details(request, pk):
    data = {}
    for i in temp_data:
        if i["id"] == pk:
            data = i
            break

    if not data:
        return Http404(f"Product with {pk} does not exist!!")

    return render(
        request,
        "products/product_details.html",
        {"data": data}
    )