# myapp/forms.py
from django import forms

USER_TYPE_CHOICES = [
    ('regular', 'Regular User'),
    ('architect', 'Architect'),
]

class CustomSignupForm(forms.Form):
    user_type = forms.ChoiceField(choices=USER_TYPE_CHOICES)

    def signup(self, request, user):
        user.profile.user_type = self.cleaned_data['user_type']
        user.profile.save()
