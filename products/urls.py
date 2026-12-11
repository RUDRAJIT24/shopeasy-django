from django.urls import path
from . import views

app_name = "products"

urlpatterns = [
    path("", views.product_list, name="list"),
    path("<int:pk>/", views.product_details, name="details"),
    path("api/<int:pk>/", views.product_json, name="json"),
    path("search/", views.search_product, name="search"),
]