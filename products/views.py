from django.shortcuts import render,redirect
from .models import Product
from django.http.response import Http404
from django.http.request import HttpRequest
from django.urls import reverse
from django.http.response import JsonResponse
from django.views.decorators.http import require_GET, require_POST, require_http_methods 
import json
from django.views.decorators.csrf import csrf_exempt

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

@csrf_exempt
@require_http_methods(['GET', 'POST'])
def product_list(request: HttpRequest):

    if request.method == "POST":
        body = json.loads(request.body)

        last_item = temp_data[-1]
        new_product = {
            "id": last_item["id"] + 1,
            "name": body["name"],
            "price": body["price"],
            "stock": body["stock"]
        }
        temp_data.append(new_product)

        return JsonResponse({
            "message": "Product added successfully",
            "status": 201
        })

    data = temp_data[:]
    max_price = request.GET.get("max_price")

    if max_price:
        for pr in temp_data:
            if pr["price"] >= int(max_price):
                data.remove(pr)

    return render(
        request, 
        "products/product_list.html",
        {"products": data}
    )

def product_details(request, pk):
    data = {}
    for i in temp_data:
        if i["id"] == pk:
            data = i
            break

    if not data:
        raise Http404(f"Product with ID '{pk}' was not found")

    return render(
        request,
        "products/product_details.html",
        {"data": data}
    )

def product_json(request, pk: int):
    data = {}

    for i in temp_data:
        if i["id"] == pk:
            data = i
            break

    if not data:
        return JsonResponse({
            "error": f"Product with ID: '{pk} does not exist.",
            "status": 404
        })

    return JsonResponse({
        "id": data["id"],
        "name": data["name"],
        "price": data["price"],
        "stock": data["stock"],
    })

def search_product(request):
    data = {}
    q = request.GET.get("q")

    for p in temp_data:
        if p['name'] == q:
            data = p
            break

    return render(
        request, 
        "products/product_details.html",
        {"data": data}
    )