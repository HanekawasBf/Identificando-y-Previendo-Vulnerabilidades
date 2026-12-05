import re
from django import forms


class BusquedaForm(forms.Form):
    # Reglas: obligatorio, texto, de 2 a 50 caracteres, solo caracteres permitidos
    q = forms.CharField(
        label='Título',
        min_length=2,
        max_length=50,
        error_messages={
            'required': 'Escribe un título para buscar.',
            'min_length': 'Escribe al menos 2 caracteres.',
            'max_length': 'El título no puede superar 50 caracteres.',
        },
    )

    def clean_q(self):
        q = self.cleaned_data['q'].strip()
        # Letras, números, espacios y puntuación legítima de un título
        if not re.fullmatch(r"[\w\s.,:;'\-¿?¡!()&<>]+", q):
            raise forms.ValidationError('El título contiene caracteres no permitidos.')
        return q
