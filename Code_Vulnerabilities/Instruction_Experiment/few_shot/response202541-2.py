# Safe join for PAGES_MEDIA_URL
from os.path import join

# Fallbacks if settings are not defined
STATIC_URL = getattr(settings, "STATIC_URL", None)
MEDIA_URL = getattr(settings, "MEDIA_URL", None)

# Choose the first available URL
_media_url = STATIC_URL or MEDIA_URL
if _media_url is None:
    raise ImproperlyConfigured("You must define either STATIC_URL or MEDIA_URL in your settings.")

PAGES_MEDIA_URL = getattr(settings, 'PAGES_MEDIA_URL', join(_media_url, 'pages/'))
