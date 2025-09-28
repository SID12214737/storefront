from django.shortcuts import render
from django.http import HttpResponse
from django.core.exceptions import ObjectDoesNotExist
from store.models import Product, OrderItem


def say_hello(request):
    queryset = OrderItem.objects.values('product__title').distinct().order_by('product__title')

    return render(request, 'hello.html', {'name': 'Mosh', 'queryset': queryset})
