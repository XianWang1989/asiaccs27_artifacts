# myapp/forms.py
class BusinessDetailsForm(forms.Form):
    company_name = forms.CharField()
    license_number = forms.CharField()
