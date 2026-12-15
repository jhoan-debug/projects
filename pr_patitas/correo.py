import json
import os
from urllib.request import Request, urlopen

from django.core.mail.backends.base import BaseEmailBackend


class BrevoBackend(BaseEmailBackend):
    """Envía los correos por la API de Brevo (HTTPS), porque Render gratis bloquea SMTP."""

    def send_messages(self, mensajes):
        for mensaje in mensajes:
            datos = {
                "sender": {"email": mensaje.from_email, "name": "Patitas del Valle"},
                "to": [{"email": correo} for correo in mensaje.to],
                "subject": mensaje.subject,
                "textContent": mensaje.body,
            }
            peticion = Request(
                "https://api.brevo.com/v3/smtp/email",
                data=json.dumps(datos).encode(),
                headers={"api-key": os.environ["BREVO_API_KEY"], "content-type": "application/json"},
            )
            urlopen(peticion, timeout=15)
        return len(mensajes)
