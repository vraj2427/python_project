from django.shortcuts import render
from django.shortcuts import redirect
from .models import Product, Category, Cart
from django.db.models import Q
from django.contrib.auth.decorators import login_required

def home(request):
    query = request.GET.get('q')
    sort = request.GET.get('sort')

    products = Product.objects.all()

    if query:
        products = products.filter(name__icontains=query)

    if sort == "low":
        products = products.order_by("price")
    elif sort == "high":
        products = products.order_by("-price")

    return render(request, "home.html", {"products": products})

def mobiles(request):
    products = Product.objects.filter(category__name="Mobiles")
    return render(request, "mobiles.html", {"products": products})


def fashion(request):
    products = Product.objects.filter(category__name="Fashion")
    return render(request, "fashion.html", {"products": products})


def electronics(request):
    products = Product.objects.filter(category__name="Electronics")
    return render(request, "electronics.html", {"products": products})


def beauty(request):
    products = Product.objects.filter(category__name="Beauty")
    return render(request, "beauty.html", {"products": products})


def appliances(request):
    products = Product.objects.filter(category__name="Appliances")
    return render(request, "appliances.html", {"products": products})



def product_detail(request, id):
    product = Product.objects.get(id=id)
    return render(request, 'detail.html', {'product': product})


@login_required
def profile(request):
    return render(request, 'profile.html')

@login_required
def orders(request):
    return render(request, 'orders.html')

@login_required
def wishlist(request):
    return render(request, 'wishlist.html')

@login_required
def add_to_cart(request, id):
    product = Product.objects.get(id=id)
    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')
@login_required
def cart_view(request):
    cart_items = Cart.objects.filter(user=request.user)

    total = 0
    for item in cart_items:
        total += item.product.price * item.quantity

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })

from .models import Cart

def remove_from_cart(request, id):
    item = Cart.objects.get(id=id)
    item.delete()
    return redirect('cart')