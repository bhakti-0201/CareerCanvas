from django import forms
from .models import resumeTemplate

class ResumeTemplateForm(forms.ModelForm):
    template_html = forms.FileField(required=True)
    template_image = forms.ImageField(required=True)

    class Meta:
        model = resumeTemplate
        fields = ['is_premium', 'price', 'description']

    def clean(self):
        cleaned_data = super().clean()
        is_premium = cleaned_data.get('is_premium')

        if is_premium and not cleaned_data.get('price'):
            pass
            # self.add_error('price', 'Price is required for premium templates.')

        return cleaned_data
