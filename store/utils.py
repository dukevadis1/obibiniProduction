from dataclasses import dataclass

from django.core.exceptions import SuspiciousOperation
from django.contrib import messages

from .models import Product


@dataclass(frozen=True)
class CartItem:
    product: Product
    quantity: int
    subtotal: object


def get_session_cart(request):
    cart = request.session.get('cart', {})
    if not isinstance(cart, dict):
        raise SuspiciousOperation('The shopping cart session is invalid.')
    for product_id, quantity in cart.items():
        if not product_id.isdecimal() or type(quantity) is not int or not 1 <= quantity <= 99:
            raise SuspiciousOperation('The shopping cart session contains invalid item data.')
    return cart


def get_cart_items(request):
    cart = get_session_cart(request)
    if not cart:
        return []

    products = Product.objects.filter(pk__in=cart.keys(), is_active=True)
    products_by_id = {str(product.pk): product for product in products}
    removed = [product_id for product_id in cart if product_id not in products_by_id]
    for product_id in removed:
        del cart[product_id]
    if removed:
        request.session.modified = True
        messages.warning(request, 'A product that is no longer available was removed from your basket.')

    return [
        CartItem(product, cart[product_id], product.price * cart[product_id])
        for product_id, product in products_by_id.items()
    ]


def get_cart_count(request):
    return sum(item.quantity for item in get_cart_items(request))
