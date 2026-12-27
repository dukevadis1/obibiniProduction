from django.db import migrations


PROCESS_STEPS = (
    (
        'Collection and receiving',
        'Bring in and identify PET material.',
        'In the proposed workflow, incoming material is identified and kept separate. Collection routes and capacity are not confirmed.',
    ),
    (
        'Manual sorting',
        'Separate PET from other materials by hand.',
        'Sorting requirements and contamination limits will be set only after they are confirmed with potential buyers.',
    ),
    (
        'Mechanical preparation',
        'Assess baled, flaked, or other PET forms.',
        'Equipment and preparation methods depend on buyer requirements. No installed machinery or production capacity is being claimed.',
    ),
    (
        'Quality checks and dispatch',
        'Record material quality and buyer requirements.',
        'A batch would be checked against an agreed specification before any supply offer. No buyer specification or offtake is confirmed yet.',
    ),
)

VIDEO_SLOTS = (
    (
        'Collection and receiving',
        'Collection & receiving',
        'An original video showing material collection and receiving will be added here.',
    ),
    (
        'Sorting PET by hand',
        'Manual sorting',
        'A video of the manual sorting process will be added here when available.',
    ),
    (
        'Buyer-led material preparation',
        'Mechanical preparation',
        'A video showing material preparation or machinery will be added here when available.',
    ),
)


def seed_production_page(apps, schema_editor):
    ProductionStep = apps.get_model('gallery', 'ProductionStep')
    ProductionVideo = apps.get_model('gallery', 'ProductionVideo')
    ProductionStep.objects.bulk_create([
        ProductionStep(
            title=title,
            summary=summary,
            description=description,
            display_order=order,
            is_active=True,
        )
        for order, (title, summary, description) in enumerate(PROCESS_STEPS, start=1)
    ])
    ProductionVideo.objects.bulk_create([
        ProductionVideo(
            title=title,
            category=category,
            description=description,
            video_file='',
            display_order=order,
            is_active=True,
        )
        for order, (title, category, description) in enumerate(VIDEO_SLOTS, start=1)
    ])


def unseed_production_page(apps, schema_editor):
    ProductionStep = apps.get_model('gallery', 'ProductionStep')
    ProductionVideo = apps.get_model('gallery', 'ProductionVideo')
    for order, (title, summary, description) in enumerate(PROCESS_STEPS, start=1):
        ProductionStep.objects.filter(
            title=title,
            summary=summary,
            description=description,
            display_order=order,
            is_active=True,
        ).delete()
    for order, (title, category, description) in enumerate(VIDEO_SLOTS, start=1):
        ProductionVideo.objects.filter(
            title=title,
            category=category,
            description=description,
            video_file='',
            display_order=order,
            is_active=True,
        ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ('gallery', '0004_productionstep_productionvideo'),
    ]

    operations = [
        migrations.RunPython(seed_production_page, unseed_production_page),
    ]
