from django.urls import path
from .views import home, cars_detail, car_by_brand

urlpatterns = [
    path('', home, name='home'),
    path('cars/<int:car_id>/', cars_detail, name = 'cars_detail'),
    path('brands/<int:brand_id>/', car_by_brand, name='car_by_brand'),
]