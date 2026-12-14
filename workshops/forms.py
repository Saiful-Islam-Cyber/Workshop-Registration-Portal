from django import forms
from .models import Registration, Workshop

class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ['full_name', 'email', 'phone', 'workshop', 'message']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Enter your full name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'you@example.com'}),
            'phone': forms.TextInput(attrs={'placeholder': '+880 1700-000000'}),
            'message': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Optional note or question...'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['workshop'].queryset = Workshop.objects.filter(registration_open=True)
        self.fields['workshop'].empty_label = "Select an open workshop"

    def clean_workshop(self):
        workshop = self.cleaned_data.get('workshop')
        if workshop and not workshop.registration_open:
            raise forms.ValidationError("Registration for this workshop is currently closed.")
        return workshop
