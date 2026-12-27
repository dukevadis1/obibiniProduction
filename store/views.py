import re
from urllib.parse import quote

from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import AddToCartForm, ContactForm, OrderEnquiryForm, SponsorInquiryForm, UpdateCartForm
from .models import BusinessContact, Order, OrderItem, Product
from .utils import get_cart_count, get_cart_items, get_session_cart


def catalog(request):
    products = Product.objects.filter(is_active=True)
    return render(request, 'store/catalog.html', {
        'products': products,
        'cart_count': get_cart_count(request),
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    return render(request, 'store/product_detail.html', {
        'product': product,
        'cart_count': get_cart_count(request),
        'add_form': AddToCartForm(),
    })


@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, pk=product_id, is_active=True)
    form = AddToCartForm(request.POST)
    if not form.is_valid():
        messages.error(request, 'Choose a quantity from 1 to 99.')
        return redirect(product.get_absolute_url())

    cart = get_session_cart(request)
    product_key = str(product.pk)
    cart[product_key] = min(cart.get(product_key, 0) + form.cleaned_data['quantity'], 99)
    request.session['cart'] = cart
    request.session.modified = True
    messages.success(request, f'{product.name} was added to your basket.')
    return redirect('store:cart')


@require_POST
def update_cart(request):
    form = UpdateCartForm(request.POST)
    if not form.is_valid():
        messages.error(request, 'That basket update was not valid.')
        return redirect('store:cart')

    product_key = str(form.cleaned_data['product_id'])
    cart = get_session_cart(request)
    if form.cleaned_data['action'] == 'remove':
        cart.pop(product_key, None)
    elif product_key in cart:
        cart[product_key] = form.cleaned_data['quantity']
    request.session['cart'] = cart
    request.session.modified = True
    return redirect('store:cart')


def cart(request):
    items = get_cart_items(request)
    return render(request, 'store/cart.html', {
        'items': items,
        'total': sum((item.subtotal for item in items), start=0),
        'cart_count': sum(item.quantity for item in items),
    })


def checkout(request):
    items = get_cart_items(request)
    if not items:
        messages.info(request, 'Add a product to your basket before submitting an order enquiry.')
        return redirect('store:catalog')

    form = OrderEnquiryForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        with transaction.atomic():
            order = Order.objects.create(
                customer_name=form.cleaned_data['customer_name'],
                phone_number=form.cleaned_data['phone_number'],
                email=form.cleaned_data['email'],
                delivery_area=form.cleaned_data['delivery_area'],
                customer_note=form.cleaned_data['customer_note'],
                total=sum((item.subtotal for item in items), start=0),
            )
            OrderItem.objects.bulk_create([
                OrderItem(
                    order=order,
                    product=item.product,
                    product_name=item.product.name,
                    unit_price=item.product.price,
                    quantity=item.quantity,
                )
                for item in items
            ])

        request.session['cart'] = {}
        return redirect('store:order_received', reference=order.reference)

    return render(request, 'store/checkout.html', {
        'items': items,
        'total': sum((item.subtotal for item in items), start=0),
        'form': form,
        'cart_count': sum(item.quantity for item in items),
    })


def order_received(request, reference):
    order = get_object_or_404(Order, reference=reference)
    contact = BusinessContact.objects.first()
    whatsapp_url = ''
    if contact and contact.whatsapp_number:
        order_message = f'Hello, I submitted order enquiry {order.reference}. Please confirm availability, payment, and delivery.'
        phone_number = re.sub(r'\D', '', contact.whatsapp_number)
        whatsapp_url = f'https://wa.me/{phone_number}?text={quote(order_message)}'
    return render(request, 'store/order_received.html', {
        'order': order,
        'whatsapp_url': whatsapp_url,
        'cart_count': get_cart_count(request),
    })


def sponsor(request):
    form = SponsorInquiryForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('store:sponsor_received')
    return render(request, 'store/sponsor.html', {
        'form': form,
        'cart_count': get_cart_count(request),
    })


def sponsor_received(request):
    return render(request, 'store/sponsor_received.html', {
        'cart_count': get_cart_count(request),
    })


def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('store:contact_received')
    return render(request, 'store/contact.html', {
        'form': form,
        'cart_count': get_cart_count(request),
    })


def contact_received(request):
    return render(request, 'store/contact_received.html', {
        'cart_count': get_cart_count(request),
    })
