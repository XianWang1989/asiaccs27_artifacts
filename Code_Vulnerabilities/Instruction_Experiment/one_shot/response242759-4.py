# signals.py
from allauth.account.signals import user_signed_up
from django.dispatch import receiver
from django.shortcuts import redirect
from django.urls import reverse

@receiver(user_signed_up)
def post_signup_redirect(request, user, **kwargs):
    user_type = user.profile.user_type
    if user_type == 'architect':
        request.session['post_signup_redirect'] = reverse('complete_architect_profile')

# middleware.py
from django.shortcuts import redirect

class PostSignupRedirectMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if request.user.is_authenticated:
            redirect_url = request.session.pop('post_signup_redirect', None)
            if redirect_url:
                return redirect(redirect_url)
        return response
