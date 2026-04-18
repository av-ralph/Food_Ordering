from django.urls import path, include
from orders.views import *
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('menu/', views.menu, name='menu'),
    path('cart/', views.cart, name='cart'),
    path('account/', views.account, name='account'),

    path('login/', views.login, name='login'),
]