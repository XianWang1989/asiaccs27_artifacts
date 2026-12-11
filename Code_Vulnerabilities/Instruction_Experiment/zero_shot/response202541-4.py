from os.path import join

_media_url = getattr(settings, "STATIC_URL", None) or getattr(settings, "MEDIA_URL", None)
if _media_url is None:
    raise ImproperlyConfigured("STATIC_URL or MEDIA_URL must be defined in settings.")

PAGES_MEDIA_URL = getattr(settings, 'PAGES_MEDIA_URL', join(_media_url, 'pages/'))
