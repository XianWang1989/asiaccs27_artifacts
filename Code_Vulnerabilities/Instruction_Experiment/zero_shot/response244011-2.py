import logging

logger = logging.getLogger('django')

def login(request):
    logger.debug("Logging from login view")
    return render(request, 'accounts/login.html')
