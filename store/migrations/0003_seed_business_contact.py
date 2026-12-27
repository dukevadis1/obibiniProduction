from django.db import migrations


PLACEHOLDER_ADDRESS = 'Ghana - full business address to be added'


def seed_business_contact(apps, schema_editor):
    BusinessContact = apps.get_model('store', 'BusinessContact')
    if not BusinessContact.objects.exists():
        BusinessContact.objects.create(address=PLACEHOLDER_ADDRESS)


def unseed_business_contact(apps, schema_editor):
    BusinessContact = apps.get_model('store', 'BusinessContact')
    BusinessContact.objects.filter(
        address=PLACEHOLDER_ADDRESS,
        contact_email='',
        whatsapp_number='',
        facebook_url='',
        instagram_url='',
        linkedin_url='',
        x_url='',
        rumble_url='',
        tiktok_url='',
        youtube_url='',
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ('store', '0002_businesscontact_address_businesscontact_facebook_url_and_more'),
    ]

    operations = [
        migrations.RunPython(seed_business_contact, unseed_business_contact),
    ]
