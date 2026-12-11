# adapters.py
from allauth.account.adapter import DefaultAccountAdapter
from django.shortcuts import resolve_url

class MyAccountAdapter(DefaultAccountAdapter):
    def get_login_redirect_url(self, request):
        user = request.user
        if hasattr(user, 'profile') and user.profile.user_type == 'architect' and not user.profile.extra_data_completed:
            return '/complete-architect-profile/'
        return super().get_login_redirect_url(request)
