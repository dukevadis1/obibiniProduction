from django.db import migrations


PHOTO_DATA = (
    (
        'Collected plastic bottles and sachets',
        'recycling-gallery/ghana-plastic-bottles.jpg',
        'Bottles and sachets gathered for recycling in Ghana.',
        'Ghana',
        'Cornelius Agordome',
        'Plastic waste (bottles and sachets).jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
    (
        'PET recovery at Sumina Recycling',
        'recycling-gallery/ghana-sumina-recycling.jpg',
        'Workers handle collected plastic at Sumina Recycling in Ghana.',
        'Ghana',
        'Lord Zico',
        'SUMINA RECYCLING.jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
    (
        'Community collection tricycle',
        'recycling-gallery/ghana-collection-tricycles.jpg',
        'A collection tricycle used to move recyclable materials in Ghana.',
        'Ghana',
        'Kwabenabaop',
        'Garbage tricycles.jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
    (
        'Manual waste collection in Ghana',
        'recycling-gallery/ghana-two-trash-pushers.jpg',
        'Two waste collectors push a handcart in Ghana.',
        'Ghana',
        'Fquasie',
        'Two trash pushers.jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
    (
        'Waste picking in Ghana',
        'recycling-gallery/ghana-waste-picker.jpg',
        'A waste picker works at a landfill site in Ghana.',
        'Ghana',
        'KwakyeEsther',
        'Waste picker at a landfill site in Ghana.jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
    (
        'Ghana cleanup crew',
        'recycling-gallery/ghana-zoomlion-cleanup.jpg',
        'Cleanup workers collect waste in Ghana.',
        'Ghana',
        'Kwabenabaop',
        'Zoomlion Workers in Cleanup.jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
    (
        'Community cleanup in Ghana',
        'recycling-gallery/ghana-cleanup-volunteers.jpg',
        'Community members take part in a cleanup in Ghana.',
        'Ghana',
        'Kwabenabaop',
        'Diana Acconcia At a Cleanup.jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
    (
        'Workers at a Lagos recycling site',
        'recycling-gallery/nigeria-wecycler-press.jpg',
        'Workers handle recyclable materials at a Wecycler site in Lagos, Nigeria.',
        'Lagos, Nigeria',
        'PhenomKenny',
        'Men toil away at a bustling Wecycler recycling site located in Lagos Mainland.jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
    (
        'Feeding bottles into recycling machinery',
        'recycling-gallery/nigeria-wecycler-bottles-machine.jpg',
        'Workers feed plastic bottles into recycling machinery at a Wecycler site in Lagos.',
        'Lagos, Nigeria',
        'PhenomKenny',
        'Plastic bottles are being deposited into the recycling machine.jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
    (
        'Loading recyclables into machinery',
        'recycling-gallery/nigeria-wecycler-mixed-machine.jpg',
        'Workers load recyclable materials into machinery at a Wecycler site in Lagos.',
        'Lagos, Nigeria',
        'PhenomKenny',
        'Recyclable materials are being deposited into the recycling machine.jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
    (
        'Sorting waste for recycling',
        'recycling-gallery/africa-sorting-waste.jpg',
        'Workers sort collected waste for recycling.',
        '',
        'Ayodele Adeniji',
        'Sorting waste for recycling.jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
    (
        'The Wecycler recycling team',
        'recycling-gallery/nigeria-wecycler-team.jpg',
        'Wecycler team members work with a collection tricycle in Lagos, Nigeria.',
        'Lagos, Nigeria',
        'NdaniTV',
        "Bilikiss Adebiyi's wecycle staff.png",
        'CC BY-SA 2.5',
        'https://creativecommons.org/licenses/by-sa/2.5/',
    ),
    (
        'Recyclables gathered for collection',
        'recycling-gallery/nigeria-wecycler-collection.jpg',
        'Recyclable materials are gathered at a Wecycler site in Lagos, Nigeria.',
        'Lagos, Nigeria',
        'NdaniTV',
        "Bilikiss Adebiyi's wecycler dump.png",
        'CC BY-SA 2.5',
        'https://creativecommons.org/licenses/by-sa/2.5/',
    ),
    (
        'Operations at a Lagos recycling site',
        'recycling-gallery/nigeria-lagos-recycling-site.jpg',
        'Workers process recyclable materials at a site in Lagos, Nigeria.',
        'Lagos, Nigeria',
        'PhenomKenny',
        'Recycling site at Lagos Mainland.jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
    (
        'Manual sorting of waste nylon',
        'recycling-gallery/africa-woman-sorting-nylons.jpg',
        'A worker manually sorts waste nylon at a recycling facility.',
        '',
        'Sunknight1995',
        'Woman sorting waste nylons at a factory.jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
    (
        'Handling plastic waste in Tanzania',
        'recycling-gallery/tanzania-handling-plastic.jpg',
        'Workers handle collected plastic waste in Tanzania.',
        'Tanzania',
        'Picsgenius',
        'Handling plastic waste.jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
    (
        'Sorting waste for recovery in Tanzania',
        'recycling-gallery/tanzania-sorting-waste.jpg',
        'Workers sort waste materials for recovery in Tanzania.',
        'Tanzania',
        'Rwebogora',
        'Taka zikifanyiwa kazi.jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
    (
        'Loading waste for transport in Tanzania',
        'recycling-gallery/tanzania-loading-waste.jpg',
        'Workers load collected waste for transport in Tanzania.',
        'Tanzania',
        'Picsgenius',
        'Taka zikipakiwa.jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
    (
        'Mechanical waste compaction in Tanzania',
        'recycling-gallery/tanzania-baling-machine.jpg',
        'A mechanical waste compactor at work in Tanzania.',
        'Tanzania',
        'Picsgenius',
        'Mtambo wa kushindilia taka.jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
    (
        'Community beach cleanup in Tanzania',
        'recycling-gallery/tanzania-beach-sorting.jpg',
        'Community members collect and sort waste during a beach cleanup in Tanzania.',
        'Tanzania',
        'Rwebogora',
        'Women cleaning and sorting beach wastes.jpg',
        'CC BY-SA 4.0',
        'https://creativecommons.org/licenses/by-sa/4.0/',
    ),
)

SERVICE_DATA = (
    (
        'PET buyer specification alignment',
        'pet-buyer-specification-alignment',
        'Clarify buyer requirements before setting a sorting specification.',
        'Discuss accepted PET form, contamination tolerance, minimum volume, pricing basis, and payment terms with potential buyers.',
    ),
    (
        'PET collection and sorting',
        'pet-collection-and-sorting',
        'Explore practical collection and sorting approaches for PET.',
        'Collection routes, sorting processes, operating capacity, and availability are still being planned and verified.',
    ),
    (
        'PET material preparation',
        'pet-material-preparation',
        'Assess material formats against confirmed buyer needs.',
        'Baled, flaked, or other PET forms remain under discussion; no production capacity or buyer acceptance has been confirmed.',
    ),
)


def seed_gallery_and_services(apps, schema_editor):
    Photo = apps.get_model('gallery', 'RecyclingPhoto')
    Service = apps.get_model('gallery', 'Service')
    photos = []
    for order, row in enumerate(PHOTO_DATA, start=1):
        title, image, alt_text, location, attribution, filename, license_name, license_url = row
        source_filename = filename.replace(' ', '_').replace("'", '%27')
        photos.append(Photo(
            title=title,
            image=image,
            alt_text=alt_text,
            location=location,
            attribution=attribution,
            modification_note='Cropped and resized to 1600 x 700',
            source_url=f'https://commons.wikimedia.org/wiki/File:{source_filename}',
            license_name=license_name,
            license_url=license_url,
            display_order=order,
            is_active=True,
        ))
    Photo.objects.bulk_create(photos)
    Service.objects.bulk_create([
        Service(
            title=title,
            slug=slug,
            summary=summary,
            description=description,
            stage='in_development',
            display_order=order,
            is_active=True,
        )
        for order, (title, slug, summary, description) in enumerate(SERVICE_DATA, start=1)
    ])


def unseed_gallery_and_services(apps, schema_editor):
    Photo = apps.get_model('gallery', 'RecyclingPhoto')
    Service = apps.get_model('gallery', 'Service')
    source_urls = [
        'https://commons.wikimedia.org/wiki/File:' + row[5].replace(' ', '_').replace("'", '%27')
        for row in PHOTO_DATA
    ]
    Photo.objects.filter(source_url__in=source_urls).delete()
    Service.objects.filter(slug__in=[row[1] for row in SERVICE_DATA]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ('gallery', '0002_recyclingphoto_modification_note'),
    ]

    operations = [
        migrations.RunPython(seed_gallery_and_services, unseed_gallery_and_services),
    ]
