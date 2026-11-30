from django import forms

from .models import ContactMessage, StudentVolunteer, current_edition


class ContactForm(forms.ModelForm):
    accept_privacy = forms.BooleanField(
        label='Acepto que mis datos de contacto sean utilizados por la organización de ESIEM (ETSi - Universidad de '
              'Sevilla) para responder a esta solicitud.',
    )

    class Meta:
        model = ContactMessage
        fields = ['kind', 'name', 'email', 'company', 'phone', 'message']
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
        self.fields['kind'].widget.attrs['class'] = 'peer sr-only'  # rendered as two option cards
        self.fields['accept_privacy'].widget.attrs['class'] = 'mt-1'

    def clean(self):
        data = super().clean()
        if data.get('kind') == ContactMessage.Kind.COMPANY:
            if not data.get('company', '').strip():
                self.add_error('company', 'Indica el nombre de la empresa o entidad.')
        else:
            data['company'] = data['phone'] = ''
        return data


class StudentVolunteerForm(forms.ModelForm):
    accept_privacy = forms.BooleanField(
        label='Acepto que mis datos sean utilizados por la organización de ESIEM (ETSi - Universidad de Sevilla) '
              'para gestionar mi participación como alumno colaborador.',
    )

    class Meta:
        model = StudentVolunteer
        fields = ['name', 'email', 'phone', 'degree', 'course', 'availability', 'previous_editions', 'comments']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Ej. Laura Martínez', 'autocomplete': 'name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'uvus@alum.us.es', 'autocomplete': 'email'}),
            'phone': forms.TextInput(attrs={'placeholder': '+34 600 000 000', 'autocomplete': 'tel'}),
            'degree': forms.TextInput(attrs={'placeholder': 'Ej. Grado en Ingeniería de Tecnologías Industriales'}),
            'comments': forms.Textarea(attrs={'rows': 3, 'placeholder': '¿Algo que debamos saber? Idiomas, preferencias de tarea...'}),
        }
        labels = {
            'phone': 'Teléfono de contacto',
            'availability': 'Disponibilidad el día del encuentro',
            'previous_editions': 'He colaborado en ediciones anteriores de ESIEM',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['course'].choices = [('', 'Selecciona tu curso')] + list(StudentVolunteer.Course.choices)
        for name in ('previous_editions', 'accept_privacy'):
            self.fields[name].widget.attrs['class'] = 'mt-1'

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if StudentVolunteer.objects.filter(edition=current_edition(), email__iexact=email).exists():
            raise forms.ValidationError('Ya hay una inscripción con este correo para esta edición.')
        return email
