# myapp/signals.py
from allauth.account.signals import user_signed_up
from django.dispatch import receiver
from django.shortcuts import redirect
from django.urls import reverse

@receiver(user_signed_up)
def handle_user_signup(request, user, **kwargs):
    user_type = user.profile.user_type
    if user_type == 'architect':
        request.session['show_business_form'] = True
