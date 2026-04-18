from django.shortcuts import render


# Create your views here.
def index(request):
    return render(request, 'orders/index.html')

def menu(request):
    return render(request, 'orders/menu.html')

def cart(request):
    return render(request, 'orders/cart.html')

def account(request):
    return render(request, 'orders/account.html')

def login(request):
    return render(request, 'users/login.html')
