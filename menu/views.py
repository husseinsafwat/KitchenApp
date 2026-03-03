from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def index(request):
    menu = [
        {"name": "Margherita Pizza", "price": 12.50, "available": True, "category": "Main Course"},
        {"name": "Caesar Salad", "price": 8.99, "available": True, "category": "Starter"},
        {"name": "Tiramisu", "price": 6.50, "available": False, "category": "Dessert"},
        {"name": "Espresso", "price": 3.00, "available": True, "category": "Beverage"},
        {"name": "Garlic Bread", "price": 4.50, "available": True, "category": "Starter"},
        {"name": "Spaghetti Carbonara", "price": 14.25, "available": True, "category": "Main Course"},
        {"name": "Gelato", "price": 5.00, "available": True, "category": "Dessert"},
        {"name": "Red Wine", "price": 7.50, "available": True, "category": "Beverage"},
        {"name": "Lasagna", "price": 15.99, "available": False, "category": "Main Course"},
        {"name": "Bruschetta", "price": 7.25, "available": True, "category": "Starter"}
    ]

    category = request.GET.get("category")
    search = request.GET.get("search")

    if category:
        menu = [item for item in menu if item['category'] == category]

    if search:
        menu = [item for item in menu if search.lower() in item['name'].lower()]

    return render(request, 'menu.html', {'items': menu , 'hello' : 'We hope to enjoy in our resturant.'})