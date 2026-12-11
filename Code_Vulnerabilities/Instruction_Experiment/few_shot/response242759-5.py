# myapp/views.py
from django.shortcuts import redirect, render

def dashboard(request):
    if request.session.pop('show_business_form', False):
        return redirect('business_details')
    return render(request, 'dashboard.html')
