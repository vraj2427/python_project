from django.urls import path
from . import views

urlpatterns = [
path('', views.home, name='home'),
path('add/<int:id>/', views.add_to_cart, name='add_to_cart'),
path('cart/', views.cart_view, name='cart'),
path('remove/<int:id>/', views.remove_from_cart, name='remove'),
path('mobiles/', views.mobiles, name='mobiles'),
path('fashion/', views.fashion, name='fashion'),
path('electronics/', views.electronics, name='electronics'),
path('beauty/', views.beauty, name='beauty'),
path('appliances/', views.appliances, name='appliances'),
path('product/<int:id>/', views.product_detail, name='detail'),
path('profile/', views.profile, name='profile'),
path('orders/', views.orders, name='orders'),
path('wishlist/', views.wishlist, name='wishlist'),

]