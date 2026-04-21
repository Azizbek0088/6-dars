from django.shortcuts import render
from .models import Brand, Car

def home(request):
    brands = Brand.objects.all()
    cars = Car.objects.all()
    context = {
        'brands': brands,
        'cars': cars,
        'title': ' Moshina Brandlari'
    }
    return render(request, 'main/index.html', context)


def cars_detail(request, car_id):
    car = Car.objects.get(id=car_id)
    brands = Brand.objects.all()
    context = {
        'car': car,
        'brand':brands
    }
    return render(request, 'main/detail.html', context)

def car_by_brand(request, brand_id):
    brands = Brand.objects.all()
    brand= Brand.objects.get(id=brand_id)
    cars = Car.objects.filter(brand=brand)

    context = {
        'brands': brands,
        'cars': cars,
        'title': brand.name
    }
    return render(request, 'main/index.html', context)