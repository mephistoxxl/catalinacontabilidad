"""
Servicio de envío de correos electrónicos
Maneja el envío de credenciales de acceso a nuevas empresas
"""
import os
import logging
from smtplib import SMTPAuthenticationError

import requests
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings

logger = logging.getLogger(__name__)

DEFAULT_LOGIN_URL = "https://www.catalinasoft-ec.com/inventario/login"


def _is_true(value):
    if isinstance(value, bool):
        return value
    if value is None:
        return False
    return str(value).strip().lower() in {"1", "true", "yes", "on"}


def _send_via_zeptomail_api(subject, html_content, body_text, from_email, to_email, to_name=""):
    """Envía correo vía API HTTP de ZeptoMail."""
    api_key = os.environ.get("ZEPTOMAIL_API_KEY", "").strip()
    if not api_key:
        print("❌ ZEPTOMAIL_API_KEY no configurado")
        logger.warning("ZEPTOMAIL_API_KEY no configurado; no se puede usar API de ZeptoMail")
        return False

    api_url = os.environ.get("ZEPTOMAIL_API_URL", "https://api.zeptomail.com/v1.1/email").strip()
    payload = {
        "from": {"address": from_email},
        "to": [{"email_address": {"address": to_email, "name": to_name or to_email}}],
        "subject": subject,
        "htmlbody": html_content,
        "textbody": body_text,
    }
    headers = {
        "accept": "application/json",
        "content-type": "application/json",
        "authorization": f"Zoho-enczapikey {api_key}",
    }

    try:
        response = requests.post(api_url, json=payload, headers=headers, timeout=20)
        if 200 <= response.status_code < 300:
            logger.info("Correo enviado vía ZeptoMail API a %s", to_email)
            return True

        print(f"❌ ZeptoMail API error {response.status_code}: {response.text[:300]}")
        logger.error(
            "ZeptoMail API rechazó el envío (%s): %s",
            response.status_code,
            response.text[:500],
        )
        return False
    except Exception as exc:
        print(f"❌ Error llamando ZeptoMail API: {exc}")
        logger.error("Error llamando ZeptoMail API: %s", exc)
        return False


def enviar_credenciales_nueva_empresa(empresa, usuario, password_temporal, email_destino=None):
    """
    Envía un correo electrónico con las credenciales de acceso
    a una nueva empresa creada desde el admin.
    
    Args:
        empresa: Instancia del modelo Empresa
        usuario: Instancia del modelo Usuario
        password_temporal: Contraseña temporal generada (string plano)
        email_destino: Email del destinatario (opcional, si no se pasa usa opciones)
    
    Returns:
        bool: True si el envío fue exitoso, False en caso contrario
    """
    try:
        print(f"\n{'='*80}")
        print(f"📧 ENVIANDO CORREO DE CREDENCIALES")
        print(f"Empresa: {empresa.razon_social}")
        print(f"Usuario: {usuario.username}")
        print(f"Email destino: {email_destino}")
        print(f"{'='*80}\n")
        
        # Datos para el template
        login_url = (
            os.environ.get("CREDENCIALES_LOGIN_URL", "").strip()
            or getattr(settings, "CREDENCIALES_LOGIN_URL", "").strip()
            or DEFAULT_LOGIN_URL
        )

        context = {
            'empresa_nombre': empresa.razon_social,
            'ruc': empresa.ruc,
            'usuario': usuario.username,
            'password': password_temporal,
            'url_login': login_url,
        }
        
        # Renderizar template HTML
        html_content = render_to_string('inventario/emails/credenciales_empresa.html', context)
        print(f"✅ Template HTML renderizado correctamente")
        
        # Crear email
        subject = f'¡Bienvenido {empresa.razon_social}!'
        from_email = settings.DEFAULT_FROM_EMAIL
        
        # Usar email_destino si se pasó, sino buscar en opciones
        if email_destino:
            to_email = email_destino
        else:
            to_email = empresa.opciones.first().correo if empresa.opciones.exists() else None
        
        if not to_email:
            print(f"❌ No se pudo enviar correo a empresa {empresa.ruc}: sin correo configurado")
            logger.warning(f"No se pudo enviar correo a empresa {empresa.ruc}: sin correo configurado")
            return False
        
        email = EmailMultiAlternatives(
            subject=subject,
            body=f"Credenciales de acceso - Usuario: {usuario.username}, Contraseña: {password_temporal}",
            from_email=from_email,
            to=[to_email]
        )
        body_text = f"Credenciales de acceso - Usuario: {usuario.username}, Contraseña: {password_temporal}"
        email.attach_alternative(html_content, "text/html")
        email.mixed_subtype = 'related'  # Para imágenes embebidas
        
        # Adjuntar logo embebido
        try:
            from email.mime.image import MIMEImage
            import urllib.request
            
            logo_url = 'https://catalina-public-assets.s3.us-east-2.amazonaws.com/Logo+PNG+-+Catalina.png'
            print(f"🔍 Descargando logo desde: {logo_url}")
            
            with urllib.request.urlopen(logo_url, timeout=10) as response:
                logo_data = response.read()
                print(f"✅ Logo descargado: {len(logo_data)} bytes")
                
                logo_img = MIMEImage(logo_data)
                logo_img.add_header('Content-ID', '<logo-catalina>')
                logo_img.add_header('Content-Disposition', 'inline', filename='logo.png')
                email.attach(logo_img)
                print(f"✅ Logo embebido adjuntado")
        except Exception as e:
            print(f"⚠️ Error adjuntando logo: {e}")
            logger.warning(f"Error adjuntando logo al email de credenciales: {e}")
        
        print(f"📨 Enviando correo a: {to_email}")
        print(f"De: {from_email}")
        print(f"Asunto: {subject}")

        use_api_first = _is_true(os.environ.get("EMAIL_USE_ZEPTOMAIL_API", "False"))
        if use_api_first:
            enviado_api = _send_via_zeptomail_api(
                subject=subject,
                html_content=html_content,
                body_text=body_text,
                from_email=from_email,
                to_email=to_email,
                to_name=getattr(usuario, "first_name", "") or getattr(usuario, "username", ""),
            )
            if enviado_api:
                print("✅ Correo enviado exitosamente por ZeptoMail API")
                return True
            print("⚠️ ZeptoMail API falló, intentando envío SMTP...")
        
        # Enviar
        try:
            email.send(fail_silently=False)
        except SMTPAuthenticationError:
            print("⚠️ SMTP Authentication Failed. Intentando ZeptoMail API como fallback...")
            enviado_api = _send_via_zeptomail_api(
                subject=subject,
                html_content=html_content,
                body_text=body_text,
                from_email=from_email,
                to_email=to_email,
                to_name=getattr(usuario, "first_name", "") or getattr(usuario, "username", ""),
            )
            if enviado_api:
                print("✅ Correo enviado exitosamente por ZeptoMail API (fallback)")
                return True
            raise

        print(f"✅ Correo de credenciales enviado exitosamente!")
        logger.info(f"✅ Correo de credenciales enviado a {to_email} para empresa {empresa.ruc}")
        return True
        
    except Exception as e:
        print(f"❌ ERROR enviando correo: {str(e)}")
        import traceback
        traceback.print_exc()
        logger.error(f"❌ Error enviando correo de credenciales a empresa {empresa.ruc}: {str(e)}")
        return False
