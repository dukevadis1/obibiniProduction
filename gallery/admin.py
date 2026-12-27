from django.contrib import admin

# Register your models here.
from django.contrib import admin
from django.db.models import Count
from django.utils.html import format_html

from .models import (
    ProductionStep,
    ProductionVideo,
    ProjectAlbum,
    ProjectPhoto,
    RecyclingPhoto,
    Service,
)


@admin.register(RecyclingPhoto)
class RecyclingPhotoAdmin(admin.ModelAdmin):
    list_display = ('preview', 'title', 'location', 'display_order', 'is_active')
    list_display_links = ('preview', 'title')
    list_editable = ('display_order', 'is_active')
    list_filter = ('is_active', 'location', 'license_name')
    search_fields = ('title', 'alt_text', 'location', 'attribution')
    readonly_fields = ('preview', 'created_at')
    ordering = ('display_order', 'pk')
    fieldsets = (
        ('Photo', {'fields': ('image', 'preview', 'title', 'alt_text', 'location')}),
        ('Source and license', {'fields': ('attribution', 'modification_note', 'source_url', 'license_name', 'license_url')}),
        ('Display', {'fields': ('focus_x', 'focus_y', 'display_order', 'is_active', 'created_at')}),
    )

    @admin.display(description='Preview')
    def preview(self, photo):
        if not photo.image:
            return 'No image'
        return format_html(
            '<img src="{}" alt="" style="width:120px;height:52px;object-fit:cover;border-radius:6px">',
            photo.image.url,
        )


class ProjectPhotoInline(admin.TabularInline):
    model = ProjectPhoto
    extra = 1
    fields = ('image', 'preview', 'alt_text', 'caption', 'taken_on', 'display_order', 'is_active')
    readonly_fields = ('preview',)

    @admin.display(description='Preview')
    def preview(self, photo):
        if not photo.image:
            return 'Upload a photo to preview it'
        return format_html(
            '<img src="{}" alt="" style="width:120px;height:72px;object-fit:cover;border-radius:6px">',
            photo.image.url,
        )


@admin.register(ProjectAlbum)
class ProjectAlbumAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'photo_count', 'display_order', 'is_active')
    list_editable = ('status', 'display_order', 'is_active')
    list_filter = ('status', 'is_active')
    search_fields = ('title', 'summary', 'description', 'location')
    prepopulated_fields = {'slug': ('title',)}
    inlines = (ProjectPhotoInline,)
    ordering = ('display_order', 'pk')
    fieldsets = (
        ('Album', {'fields': ('title', 'slug', 'summary', 'description', 'location')}),
        ('Status and display', {'fields': ('status', 'display_order', 'is_active', 'created_at')}),
    )
    readonly_fields = ('created_at',)

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(photo_count=Count('photos'))

    @admin.display(description='Photos', ordering='photo_count')
    def photo_count(self, album):
        return album.photo_count


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'stage', 'display_order', 'is_active')
    list_editable = ('stage', 'display_order', 'is_active')
    search_fields = ('title', 'summary', 'description')
    prepopulated_fields = {'slug': ('title',)}
    ordering = ('display_order', 'pk')


@admin.register(ProductionStep)
class ProductionStepAdmin(admin.ModelAdmin):
    list_display = ('title', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    search_fields = ('title', 'summary', 'description')
    ordering = ('display_order', 'pk')


@admin.register(ProductionVideo)
class ProductionVideoAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'has_video',
        'show_on_services_page',
        'show_on_about_page',
        'display_order',
        'is_active',
    )
    list_editable = ('display_order', 'is_active')
    list_filter = ('is_active', 'show_on_services_page', 'show_on_about_page', 'category')
    search_fields = ('title', 'category', 'description')
    ordering = ('display_order', 'pk')
    fieldsets = (
        ('Video', {'fields': ('title', 'category', 'description', 'video_file')}),
        ('Poster image', {'fields': ('cover_image', 'cover_alt')}),
        ('Page video slots', {'fields': ('show_on_services_page', 'show_on_about_page')}),
        ('Display', {'fields': ('display_order', 'is_active')}),
    )

    @admin.display(boolean=True, description='Video uploaded')
    def has_video(self, video):
        return bool(video.video_file)
