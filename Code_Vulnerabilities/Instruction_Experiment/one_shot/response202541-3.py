# Fallback safely if both STATIC_URL and MEDIA_URL are not set
_media_url = getattr(settings, "STATIC_URL", None) or getattr(settings, "MEDIA_URL", None)

if _media_url is None:
    raise ImproperlyConfigured("You must define either STATIC_URL or MEDIA_URL in settings.")

PAGES_MEDIA_URL = getattr(settings, 'PAGES_MEDIA_URL', join(_media_url, 'pages/'))
