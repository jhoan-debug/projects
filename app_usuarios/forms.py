from django.contrib.auth.forms import SetPasswordForm
from django.core.exceptions import ValidationError


class NuevaClaveForm(SetPasswordForm):
    def clean_new_password1(self):
        clave = self.cleaned_data["new_password1"]
        if any(letra.isspace() for letra in clave):
            raise ValidationError("No se permiten espacios en la contraseña.")
        return clave
