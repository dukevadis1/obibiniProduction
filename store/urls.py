from django.urls import path

from . import views

app_name = 'store'

urlpatterns = [
    path('', views.catalog, name='catalog'),
    path('cart/', views.cart, name='cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/update/', views.update_cart, name='update_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('contact/', views.contact, name='contact'),
    path('contact/received/', views.contact_received, name='contact_received'),
    path('sponsor/', views.sponsor, name='sponsor'),
    path('sponsor/received/', views.sponsor_received, name='sponsor_received'),
    path('orders/<uuid:reference>/received/', views.order_received, name='order_received'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
]
