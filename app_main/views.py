from django.shortcuts import render
from .models import Products

def products(request):

    products = Products.objects.all()

    return render(request, 'products.html', {'products':products})


