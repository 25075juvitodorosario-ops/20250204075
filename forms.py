from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    # Kampu hakat (honeypot) atu hapara spam. Visitante la haree.
    website = forms.CharField(required=False, widget=forms.TextInput(attrs={
        "tabindex": "-1", "autocomplete": "off", "aria-hidden": "true"}))

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ita-nia naran", "autocomplete": "name"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "email@ezemplu.com", "autocomplete": "email"}),
            "subject": forms.TextInput(attrs={"class": "form-control", "placeholder": "Assuntu"}),
            "message": forms.Textarea(attrs={"class": "form-control", "rows": 5, "placeholder": "Hakerek ita-nia mensajen iha ne'e"}),
        }
        labels = {"name": "Naran", "email": "Email", "subject": "Assuntu", "message": "Mensajen"}
        error_messages = {
            "name": {"required": "Favor hatama naran."},
            "email": {"required": "Favor hatama email.", "invalid": "Email la válidu."},
            "subject": {"required": "Favor hatama assuntu."},
            "message": {"required": "Favor hakerek mensajen."},
        }
