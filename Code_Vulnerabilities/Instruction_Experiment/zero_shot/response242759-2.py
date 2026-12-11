# forms.py
from allauth.account.forms import SignupForm
from django import forms

class CustomSignupForm(SignupForm):
    USER_TYPE_CHOICES = (
        ('user', 'User'),
        ('architect', 'Architect'),
        ('contractor', 'Contractor'),
    )

    user_type = forms.ChoiceField(choices=USER_TYPE_CHOICES, required=True)

    def save(self, request):
        user = super(CustomSignupForm, self).save(request)
        user.profile.user_type = self.cleaned_data['user_type']
        user.profile.save()
        return user
