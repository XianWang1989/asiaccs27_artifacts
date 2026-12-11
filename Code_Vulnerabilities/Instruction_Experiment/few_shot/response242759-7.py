# myapp/views.py
from django.views.generic.edit import FormView
from .forms import BusinessDetailsForm

class BusinessDetailsView(FormView):
    template_name = 'business_details.html'
    form_class = BusinessDetailsForm
    success_url = '/dashboard/'

    def form_valid(self, form):
        # Save form data to user's profile or related model
        return super().form_valid(form)
