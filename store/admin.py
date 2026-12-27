from django.contrib import admin

# Register your models here.
from django.contrib import admin

from .models import BusinessContact, ContactMessage, Order, OrderItem, Product, SponsorInquiry


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_featured', 'is_active', 'sort_order')
    list_editable = ('is_featured', 'is_active', 'sort_order')
    list_filter = ('is_active', 'is_featured', 'category')
    search_fields = ('name', 'category', 'short_description', 'description')
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('sort_order', 'name')


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    can_delete = False
    readonly_fields = ('product', 'product_name', 'unit_price', 'quantity')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('reference', 'customer_name', 'phone_number', 'status', 'total', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('reference', 'customer_name', 'phone_number', 'email')
    readonly_fields = ('reference', 'total', 'created_at')
    inlines = (OrderItemInline,)
    ordering = ('-created_at',)


@admin.register(BusinessContact)
class BusinessContactAdmin(admin.ModelAdmin):
    list_display = ('address', 'contact_email', 'whatsapp_number')
    fieldsets = (
        ('Business details', {'fields': ('address', 'contact_email', 'whatsapp_number')}),
        ('Footer credit', {'fields': ('footer_credit_url',)}),
        ('Social profiles', {
            'fields': (
                'facebook_url',
                'instagram_url',
                'linkedin_url',
                'x_url',
                'rumble_url',
                'tiktok_url',
                'youtube_url',
            ),
        }),
    )

    def has_add_permission(self, request):
        return not BusinessContact.objects.exists() and super().has_add_permission(request)


@admin.register(SponsorInquiry)
class SponsorInquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'organization', 'support_area', 'status', 'created_at')
    list_filter = ('status', 'support_area', 'created_at')
    list_editable = ('status',)
    search_fields = ('name', 'organization', 'email', 'phone_number', 'message')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'organization', 'topic', 'status', 'created_at')
    list_filter = ('status', 'topic', 'created_at')
    list_editable = ('status',)
    search_fields = ('name', 'organization', 'email', 'phone_number', 'message')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
