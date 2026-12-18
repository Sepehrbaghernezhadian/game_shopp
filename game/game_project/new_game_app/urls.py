from django.urls import path
from . import views

urlpatterns = [
    path('product/<int:id>/', views.prod, name='product_detail'),
    path('anjammidam/', views.anjammidam_page, name='anjammidam'),
]