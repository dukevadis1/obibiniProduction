import re

from .models import BusinessContact


def footer_contact(_request):
    contact = BusinessContact.objects.order_by('pk').first()
    social_profiles = [
        ('Facebook', 'facebook_url', 'facebook'),
        ('Instagram', 'instagram_url', 'instagram'),
        ('LinkedIn', 'linkedin_url', 'linkedin'),
        ('X', 'x_url', 'x'),
        ('Rumble', 'rumble_url', 'rumble'),
        ('TikTok', 'tiktok_url', 'tiktok'),
        ('YouTube', 'youtube_url', 'youtube'),
    ]
    links = [
        {
            'name': name,
            'url': getattr(contact, field, '') if contact else '',
            'icon': icon,
        }
        for name, field, icon in social_profiles
    ]
    if contact and contact.whatsapp_number:
        phone_number = re.sub(r'\D', '', contact.whatsapp_number)
        links.append({
            'name': 'WhatsApp',
            'url': f'https://wa.me/{phone_number}',
            'icon': 'whatsapp',
        })
    return {
        'business_contact': contact,
        'footer_social_links': links,
    }
