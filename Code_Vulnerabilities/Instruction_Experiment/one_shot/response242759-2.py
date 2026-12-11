# forms.py
from django import forms
from allauth.account.forms import SignupForm

class CustomSignupForm(SignupForm):
    USER_TYPE_CHOICES = (
        ('client', 'Client'),
        ('architect', 'Architect'),
    )
    user_type = forms.ChoiceField(choices=USER_TYPE_CHOICES)

    def save(self, request):
        user = super().save(request)
        user.profile.user_type = self.cleaned_data['user_type']
        user.profile.save()
        return user
