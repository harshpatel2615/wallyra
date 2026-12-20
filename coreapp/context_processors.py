from django.conf import settings

def site_settings(request):
    """
    Context processor to make site settings available in all templates.
    """
    return {
        'site_name': 'Wallyra',
        'site_tagline': 'Captured by Nature. Created for Your Screen.',
        'ga_measurement_id': getattr(settings, 'GA_MEASUREMENT_ID', ''),
        'adsense_publisher_id': getattr(settings, 'ADSENSE_PUBLISHER_ID', ''),
        'adsense_enabled': getattr(settings, 'ADSENSE_ENABLED', False),
    }
