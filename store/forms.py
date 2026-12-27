from django import forms

from .models import ContactMessage, SponsorInquiry


class AddToCartForm(forms.Form):
    quantity = forms.IntegerField(min_value=1, max_value=99, initial=1)


class UpdateCartForm(forms.Form):
    product_id = forms.IntegerField(min_value=1)
    quantity = forms.IntegerField(min_value=1, max_value=99, required=False)
    action = forms.ChoiceField(choices=(('update', 'Update'), ('remove', 'Remove')))

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get('action') == 'update' and not cleaned_data.get('quantity'):
            self.add_error('quantity', 'Enter a quantity from 1 to 99.')
        return cleaned_data


class OrderEnquiryForm(forms.Form):
    customer_name = forms.CharField(max_length=120, label='Your name')
    phone_number = forms.CharField(max_length=25, label='Phone or WhatsApp number')
    email = forms.EmailField(required=False)
    delivery_area = forms.CharField(max_length=120, required=False, label='Town / area')
    customer_note = forms.CharField(
        required=False,
        label='Anything we should know?',
        widget=forms.Textarea(attrs={'rows': 3}),
    )


class SponsorInquiryForm(forms.ModelForm):
    class Meta:
        model = SponsorInquiry
        fields = ('name', 'organization', 'email', 'phone_number', 'support_area', 'message')
        labels = {
            'name': 'Your name',
            'organization': 'Organization (optional)',
            'email': 'Email address',
            'phone_number': 'Phone or WhatsApp number (optional)',
            'support_area': 'What would you like to support?',
            'message': 'Tell us a little about your interest',
        }
        widgets = {
            'message': forms.Textarea(attrs={'rows': 5}),
        }


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ('name', 'organization', 'email', 'phone_number', 'topic', 'message')
        labels = {
            'name': 'Your name',
            'organization': 'Organization (optional)',
            'email': 'Email address',
            'phone_number': 'Phone or WhatsApp number (optional)',
            'topic': 'What would you like to discuss?',
            'message': 'Your message',
        }
        widgets = {
            'message': forms.Textarea(attrs={'rows': 5}),
        }
