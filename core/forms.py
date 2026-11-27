from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    accept_privacy = forms.BooleanField(
        label='Acepto que mis datos de contacto sean utilizados por la organización de ESIEM (ETSi - Universidad de '
              'Sevilla) para responder a esta solicitud.',
    )

    class Meta:
        model = ContactMessage
        fields = ['kind', 'name', 'email', 'company', 'phone', 'interest', 'message']
        widgets = {
            'kind': forms.RadioSelect,
            'name': forms.TextInput(attrs={'placeholder': 'Ej. Laura Martínez', 'autocomplete': 'name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'nombre@empresa.com', 'autocomplete': 'email'}),
            'company': forms.TextInput(attrs={'placeholder': 'Nombre de tu empresa o entidad', 'autocomplete': 'organization'}),
            'phone': forms.TextInput(attrs={'placeholder': '+34 600 000 000', 'autocomplete': 'tel'}),
            'message': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Cuéntanos brevemente cómo podemos ayudarte...'}),
        }
        labels = {'name': 'Nombre y apellidos', 'company': 'Nombre de la empresa / entidad', 'phone': 'Teléfono de contacto'}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['interest'].choices = self.fields['interest'].choices[1:]  # no empty «---------»
        self.fields['interest'].required = False
        self.fields['kind'].widget.attrs['class'] = 'peer sr-only'  # rendered as two option cards
        self.fields['accept_privacy'].widget.attrs['class'] = 'mt-1'

    def clean(self):
        data = super().clean()
        if data.get('kind') == ContactMessage.Kind.COMPANY:
            if not data.get('company', '').strip():
                self.add_error('company', 'Indica el nombre de la empresa o entidad.')
        else:
            data['company'] = data['phone'] = data['interest'] = ''
        return data
