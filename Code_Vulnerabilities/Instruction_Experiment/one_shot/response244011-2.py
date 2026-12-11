import logging

logr = logging.getLogger(__name__)

def login(request):
    logr.debug("THIS BETTER WORK >:O")
    return render(request, 'accounts/login.html', {})
