from django.db import models

# Create your models here.
from decimal import Decimal
from uuid import uuid4

from django.core.validators import MinValueValidator, RegexValidator
from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=140)
    slug = models.SlugField(max_length=160, unique=True)
    category = models.CharField(max_length=80, blank=True)
    short_description = models.CharField(max_length=220)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    image = models.ImageField(upload_to='products/%Y/%m/')
    image_alt = models.CharField(max_length=255, blank=True)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('sort_order', 'name')

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        from django.urls import reverse

        return reverse('store:product_detail', kwargs={'slug': self.slug})


class BusinessContact(models.Model):
    address = models.CharField(
        max_length=240,
        blank=True,
        default='Ghana - full business address to be added',
        help_text='Update this placeholder with your public business address.',
    )
    footer_credit_url = models.URLField(
        blank=True,
        max_length=500,
        help_text='Website for the “Empowered by DukeVadis Group” footer link.',
    )
    facebook_url = models.URLField(blank=True, max_length=500)
    instagram_url = models.URLField(blank=True, max_length=500)
    linkedin_url = models.URLField(blank=True, max_length=500)
    x_url = models.URLField(blank=True, max_length=500)
    rumble_url = models.URLField(blank=True, max_length=500)
    tiktok_url = models.URLField(blank=True, max_length=500)
    youtube_url = models.URLField(blank=True, max_length=500)
    whatsapp_number = models.CharField(
        max_length=15,
        blank=True,
        validators=[RegexValidator(r'^\d{10,15}$', 'Enter 10 to 15 digits including country code.')],
        help_text='Include country code, digits only (for example, 233XXXXXXXXX).'
    )
    contact_email = models.EmailField(blank=True)

    def __str__(self):
        return 'Store contact'


class Order(models.Model):
    class Status(models.TextChoices):
        NEW = 'new', 'New enquiry'
        CONTACTED = 'contacted', 'Customer contacted'
        COMPLETED = 'completed', 'Completed'
        CANCELLED = 'cancelled', 'Cancelled'

    reference = models.UUIDField(default=uuid4, unique=True, editable=False)
    customer_name = models.CharField(max_length=120)
    phone_number = models.CharField(max_length=25)
    email = models.EmailField(blank=True)
    delivery_area = models.CharField(max_length=120, blank=True)
    customer_note = models.TextField(blank=True)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.NEW)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('-created_at',)

    def __str__(self):
        return f'Order {self.reference}'


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, null=True, blank=True, on_delete=models.SET_NULL)
    product_name = models.CharField(max_length=140)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveSmallIntegerField(validators=[MinValueValidator(1)])

    def __str__(self):
        return f'{self.quantity} × {self.product_name}'


class SponsorInquiry(models.Model):
    class SupportArea(models.TextChoices):
        COLLECTION = 'collection', 'Community collection'
        EQUIPMENT = 'equipment', 'Equipment and processing'
        JOBS = 'jobs', 'Skills, training, and jobs'
        LOCAL_AUTHORITY = 'local_authority', 'Local-authority collaboration'
        OTHER = 'other', 'Other'

    class Status(models.TextChoices):
        NEW = 'new', 'New enquiry'
        CONTACTED = 'contacted', 'Sponsor contacted'
        CLOSED = 'closed', 'Closed'

    name = models.CharField(max_length=120)
    organization = models.CharField(max_length=140, blank=True)
    email = models.EmailField()
    phone_number = models.CharField(max_length=25, blank=True)
    support_area = models.CharField(max_length=20, choices=SupportArea.choices, default=SupportArea.OTHER)
    message = models.TextField()
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('-created_at',)

    def __str__(self):
        return f'Sponsorship enquiry from {self.name}'


class ContactMessage(models.Model):
    class Topic(models.TextChoices):
        BUYER = 'buyer', 'PET buying requirements'
        PARTNERSHIP = 'partnership', 'Local-authority or community partnership'
        SPONSORSHIP = 'sponsorship', 'Project sponsorship'
        SKILLS = 'skills', 'Skills and future job opportunities'
        STORE = 'store', 'Store and products'
        OTHER = 'other', 'Other'

    class Status(models.TextChoices):
        NEW = 'new', 'New message'
        REPLIED = 'replied', 'Replied'
        CLOSED = 'closed', 'Closed'

    name = models.CharField(max_length=120)
    organization = models.CharField(max_length=140, blank=True)
    email = models.EmailField()
    phone_number = models.CharField(max_length=25, blank=True)
    topic = models.CharField(max_length=20, choices=Topic.choices, default=Topic.OTHER)
    message = models.TextField()
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('-created_at',)

    def __str__(self):
        return f'Contact message from {self.name}'
