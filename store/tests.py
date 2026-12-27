from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import BusinessContact, ContactMessage, Order, OrderItem, Product, SponsorInquiry


class StoreTests(TestCase):
    def create_product(self, *, is_active=True):
        return Product.objects.create(
            name='Recycled material sample',
            slug=f'recycled-material-sample-{Product.objects.count() + 1}',
            short_description='An example listing for the store.',
            price=Decimal('12.50'),
            image='products/sample.jpg',
            is_active=is_active,
        )

    def test_catalog_only_lists_active_products(self):
        active_product = self.create_product()
        self.create_product(is_active=False)

        response = self.client.get(reverse('store:catalog'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, active_product.name)
        self.assertEqual(response.content.decode().count('class="product-card glass-card"'), 1)

    def test_header_basket_has_icon_and_item_count(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'class="basket-icon"')
        self.assertContains(response, 'class="basket-label">Basket</span>')
        self.assertContains(response, 'class="basket-count">0</span>')

    def test_footer_uses_editable_address_and_social_profiles(self):
        contact = BusinessContact.objects.get()
        self.assertEqual(contact.address, 'Ghana - full business address to be added')

        response = self.client.get(reverse('home'))
        self.assertContains(response, 'Facebook profile link to be added')
        self.assertContains(response, 'Ghana - full business address to be added')
        self.assertContains(response, 'Empowered by DukeVadis Group')

        contact.facebook_url = 'https://www.facebook.com/obibininortey'
        contact.footer_credit_url = 'https://dukevadis.example'
        contact.save()
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'href="https://www.facebook.com/obibininortey"')
        self.assertContains(
            response,
            '<a class="footer-credit-link" href="https://dukevadis.example" target="_blank" rel="noopener noreferrer">Empowered by DukeVadis Group',
        )

    def test_admin_can_edit_footer_credit_website(self):
        admin_user = get_user_model().objects.create_superuser(
            username='siteadmin',
            email='admin@example.com',
            password='test-password',
        )
        self.client.force_login(admin_user)
        contact = BusinessContact.objects.get()

        response = self.client.get(reverse('admin:store_businesscontact_change', args=(contact.pk,)))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'name="footer_credit_url"')

    def test_contact_page_saves_messages_for_follow_up(self):
        response = self.client.post(reverse('store:contact'), {
            'name': 'Kojo Example',
            'organization': 'Community Group',
            'email': 'kojo@example.com',
            'phone_number': '',
            'topic': ContactMessage.Topic.PARTNERSHIP,
            'message': 'We would like to discuss a potential collaboration.',
        }, follow=True)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Your message has been saved')
        contact_message = ContactMessage.objects.get()
        self.assertEqual(contact_message.email, 'kojo@example.com')
        self.assertEqual(contact_message.status, ContactMessage.Status.NEW)

    def test_sponsorship_button_leads_to_nonpayment_enquiry(self):
        response = self.client.post(reverse('store:sponsor'), {
            'name': 'Akua Example',
            'organization': 'Local partner',
            'email': 'akua@example.com',
            'phone_number': '',
            'support_area': SponsorInquiry.SupportArea.JOBS,
            'message': 'Interested in skills and job opportunities.',
        }, follow=True)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'No payment was collected')
        inquiry = SponsorInquiry.objects.get()
        self.assertEqual(inquiry.support_area, SponsorInquiry.SupportArea.JOBS)
        self.assertEqual(inquiry.status, SponsorInquiry.Status.NEW)

    def test_checkout_saves_enquiry_and_clears_basket_without_payment(self):
        product = self.create_product()
        add_response = self.client.post(
            reverse('store:add_to_cart', kwargs={'product_id': product.pk}),
            {'quantity': '2'},
        )
        self.assertEqual(add_response.status_code, 302)
        self.assertEqual(self.client.session['cart'], {str(product.pk): 2})

        response = self.client.post(reverse('store:checkout'), {
            'customer_name': 'Ama Example',
            'phone_number': '0240000000',
            'email': 'ama@example.com',
            'delivery_area': 'Accra',
            'customer_note': 'Please confirm availability.',
        }, follow=True)

        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            Order.objects.exists(),
            f'Checkout did not save an order: {response.content.decode()[:300]}',
        )
        order = Order.objects.get()
        order_item = OrderItem.objects.get(order=order)
        self.assertContains(response, 'No payment has been taken')
        self.assertEqual(order.customer_name, 'Ama Example')
        self.assertEqual(order.total, Decimal('25.00'))
        self.assertEqual(order_item.product_name, product.name)
        self.assertEqual(order_item.quantity, 2)
        self.assertEqual(self.client.session.get('cart'), {})
