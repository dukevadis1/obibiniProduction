from django.db import models

# Create your models here.
from django.core.validators import FileExtensionValidator, MaxValueValidator, MinValueValidator
from django.db import models


class RecyclingPhoto(models.Model):
    title = models.CharField(max_length=140)
    image = models.ImageField(upload_to='recycling-gallery/%Y/%m/')
    alt_text = models.CharField(max_length=255)
    location = models.CharField(max_length=120, blank=True)
    attribution = models.CharField(max_length=180, blank=True)
    modification_note = models.CharField(max_length=180, blank=True)
    source_url = models.URLField(max_length=500, blank=True)
    license_name = models.CharField(max_length=40, blank=True)
    license_url = models.URLField(max_length=500, blank=True)
    focus_x = models.PositiveSmallIntegerField(
        default=50, validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    focus_y = models.PositiveSmallIntegerField(
        default=50, validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('display_order', 'pk')

    def __str__(self):
        return self.title


class ProjectAlbum(models.Model):
    class Status(models.TextChoices):
        PLANNED = 'planned', 'Planned'
        IN_PROGRESS = 'in_progress', 'In progress'
        COMPLETED = 'completed', 'Completed'

    title = models.CharField(max_length=140)
    slug = models.SlugField(max_length=160, unique=True)
    summary = models.CharField(max_length=220)
    description = models.TextField(blank=True)
    location = models.CharField(max_length=120, blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PLANNED)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('display_order', 'pk')
        verbose_name = 'Project album'
        verbose_name_plural = 'Project albums'

    def __str__(self):
        return self.title


class ProjectPhoto(models.Model):
    album = models.ForeignKey(ProjectAlbum, on_delete=models.CASCADE, related_name='photos')
    image = models.ImageField(upload_to='project-albums/%Y/%m/')
    alt_text = models.CharField(
        max_length=255,
        help_text='Describe the visible scene for visitors using screen readers.',
    )
    caption = models.CharField(max_length=220, blank=True)
    taken_on = models.DateField(blank=True, null=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('display_order', 'pk')
        verbose_name = 'Project photo'
        verbose_name_plural = 'Project photos'

    def __str__(self):
        return self.caption or self.alt_text


class Service(models.Model):
    class Stage(models.TextChoices):
        IN_DEVELOPMENT = 'in_development', 'In development'
        AVAILABLE = 'available', 'Available'

    title = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, unique=True)
    summary = models.CharField(max_length=220)
    description = models.TextField()
    stage = models.CharField(max_length=20, choices=Stage.choices, default=Stage.IN_DEVELOPMENT)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('display_order', 'pk')

    def __str__(self):
        return self.title


class ProductionStep(models.Model):
    title = models.CharField(max_length=120)
    summary = models.CharField(max_length=220)
    description = models.TextField()
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('display_order', 'pk')

    def __str__(self):
        return self.title


class ProductionVideo(models.Model):
    title = models.CharField(max_length=140)
    category = models.CharField(max_length=80, blank=True)
    description = models.TextField(blank=True)
    video_file = models.FileField(
        upload_to='production/videos/%Y/%m/',
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=('mp4', 'webm'))],
        help_text='Upload an MP4 or WebM video. Leave empty to keep this as a video placeholder.',
    )
    cover_image = models.ImageField(upload_to='production/covers/%Y/%m/', blank=True)
    cover_alt = models.CharField(max_length=255, blank=True)
    show_on_services_page = models.BooleanField(
        default=False,
        help_text='Include this active video in the Services page player selector.',
    )
    show_on_about_page = models.BooleanField(
        default=False,
        help_text='Include this active video in the About page player selector.',
    )
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('display_order', 'pk')

    def __str__(self):
        return self.title
