import os
from django.http import JsonResponse

def env_debug(request):
    return JsonResponse(dict(os.environ))
