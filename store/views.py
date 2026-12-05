from django.shortcuts import render

from django.http import HttpResponse

from .models import Product

# Create your views here.

def catalog(request):
    products = Product.objects.filter(is_active=True)

    return render(request, 'catalog.html', {
        'products': products
    })