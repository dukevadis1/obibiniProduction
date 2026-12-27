from django.db import migrations


SERVICE_VIDEOS = (
    {
        'title': 'Services video 1',
        'category': 'Services',
        'description': '',
        'video_file': 'production/videos/services-video-01.mp4',
        'show_on_services_page': True,
        'show_on_about_page': False,
        'display_order': 1,
        'is_active': True,
    },
    {
        'title': 'Services video 2',
        'category': 'Services',
        'description': '',
        'video_file': 'production/videos/services-video-02.mp4',
        'show_on_services_page': True,
        'show_on_about_page': False,
        'display_order': 2,
        'is_active': True,
    },
)


def seed_services_videos(apps, schema_editor):
    ProductionVideo = apps.get_model('gallery', 'ProductionVideo')
    for video in SERVICE_VIDEOS:
        ProductionVideo.objects.get_or_create(
            title=video['title'],
            defaults=video,
        )


class Migration(migrations.Migration):
    dependencies = [
        ('gallery', '0009_productionvideo_show_on_about_page'),
    ]

    operations = [
        migrations.RunPython(seed_services_videos, migrations.RunPython.noop),
    ]
