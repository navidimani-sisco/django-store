from django.shortcuts import render
from django.http import HttpResponse

from store.models import Product
# Create your views here.

def home(request):
    # return HttpResponse('Welcome to Django Store!')

    latest_products = Product.objects.filter(
        is_active=True
    ).order_by('-created_at')[:8]

    cheapest_products = Product.objects.filter(
        is_active=True
    ).order_by('price')[:8]

    featured_products = Product.objects.filter(
        is_active=True,
        is_featured=True
    )[:8]

    return render(request, 'home.html', {
        'latest_products': latest_products,
        'cheapest_products': cheapest_products,
        'featured_products': featured_products,
    })