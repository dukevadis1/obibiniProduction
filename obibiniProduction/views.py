from django.db.models import Count, Prefetch, Q
from django.shortcuts import get_object_or_404, render
from django.urls import reverse

from .process_guides import IMPACT_GUIDES, PROCESS_GUIDES, TOPIC_GUIDES
from gallery.models import (
    ProductionStep,
    ProductionVideo,
    ProjectAlbum,
    ProjectPhoto,
    RecyclingPhoto,
    Service,
)
from store.models import Product
from store.utils import get_cart_count


def home(request):
    return render(request, 'home.html', {
        'photos': RecyclingPhoto.objects.filter(is_active=True),
        'products': Product.objects.filter(is_active=True)[:4],
        'cart_count': get_cart_count(request),
    })


def _get_page_videos(selection_field):
    selected_videos = list(
        ProductionVideo.objects.filter(
            is_active=True,
            **{selection_field: True},
        ).order_by('display_order', 'pk')
    )
    videos = [video for video in selected_videos if video.video_file]
    placeholder_video = videos[0] if videos else (
        selected_videos[0] if selected_videos else None
    )
    return videos, placeholder_video


def about(request):
    about_videos, about_video = _get_page_videos('show_on_about_page')
    return render(request, 'about.html', {
        'about_videos': about_videos,
        'about_video': about_video,
        'cart_count': get_cart_count(request),
    })


def services(request):
    services_videos, services_video = _get_page_videos('show_on_services_page')
    return render(request, 'services.html', {
        'services': Service.objects.filter(is_active=True),
        'services_videos': services_videos,
        'services_video': services_video,
        'cart_count': get_cart_count(request),
    })


def production(request):
    return render(request, 'production.html', {
        'process_steps': ProductionStep.objects.filter(is_active=True),
        'production_videos': ProductionVideo.objects.filter(is_active=True),
        'cart_count': get_cart_count(request),
    })


def project_gallery(request):
    albums = ProjectAlbum.objects.filter(is_active=True).annotate(
        photo_count=Count('photos', filter=Q(photos__is_active=True)),
    ).prefetch_related(
        Prefetch(
            'photos',
            queryset=ProjectPhoto.objects.filter(is_active=True),
            to_attr='active_photos',
        ),
    )
    return render(request, 'project_gallery.html', {
        'albums': albums,
        'cart_count': get_cart_count(request),
    })


def project_album(request, slug):
    album = get_object_or_404(ProjectAlbum, slug=slug, is_active=True)
    return render(request, 'project_album.html', {
        'album': album,
        'photos': ProjectPhoto.objects.filter(album=album, is_active=True),
        'other_albums': ProjectAlbum.objects.filter(is_active=True).exclude(pk=album.pk),
        'cart_count': get_cart_count(request),
    })


def impact_guide(request, slug):
    guide_data = IMPACT_GUIDES[slug]
    journey = [
        {
            'number': item['number'],
            'title': item['title'],
            'url': reverse(item['url_name']),
        }
        for item in IMPACT_GUIDES.values()
    ]
    return render(request, 'impact_guide.html', {
        'guide': {
            **guide_data,
            'cta_url': reverse(guide_data['cta_url_name']),
        },
        'journey': journey,
        'cart_count': get_cart_count(request),
    })


def _render_learning_guide(
    request,
    slug,
    guides,
    journey_label,
    number_label,
    default_status,
    first_previous,
    last_next,
):
    guide_data = guides[slug]
    photo = None
    if guide_data['photo_title']:
        photo = RecyclingPhoto.objects.filter(
            is_active=True,
            title=guide_data['photo_title'],
        ).first()

    guide_order = tuple(guides)
    guide_index = guide_order.index(slug)

    def navigation_item(guide_slug):
        item = guides[guide_slug]
        return {
            'number': item['number'],
            'title': item['title'],
            'url': reverse(item['url_name']),
            'number_label': number_label,
        }

    journey = [navigation_item(guide_slug) for guide_slug in guide_order]
    previous_guide = (
        navigation_item(guide_order[guide_index - 1])
        if guide_index
        else first_previous
    )
    next_guide = (
        navigation_item(guide_order[guide_index + 1])
        if guide_index + 1 < len(guide_order)
        else last_next
    )

    return render(request, 'process_guide.html', {
        'guide': {
            **guide_data,
            'photo': photo,
            'number_label': number_label,
            'status_label': guide_data.get('status_label', default_status),
        },
        'journey': journey,
        'journey_label': journey_label,
        'previous_guide': previous_guide,
        'next_guide': next_guide,
        'cart_count': get_cart_count(request),
    })


def process_guide(request, slug):
    overview = {'title': 'Production overview', 'url': reverse('production')}
    return _render_learning_guide(
        request,
        slug,
        PROCESS_GUIDES,
        'Explore the four recycling steps',
        'STEP',
        'EDUCATIONAL GUIDE · PROPOSED WORKFLOW',
        overview,
        overview,
    )


def topic_guide(request, slug):
    return _render_learning_guide(
        request,
        slug,
        TOPIC_GUIDES,
        'Explore related PET learning topics',
        'TOPIC',
        'EDUCATIONAL GUIDE',
        {'title': 'Production overview', 'url': reverse('production')},
        {'title': 'PET buyer proof annex', 'url': f"{reverse('home')}#buyer-proof"},
    )
