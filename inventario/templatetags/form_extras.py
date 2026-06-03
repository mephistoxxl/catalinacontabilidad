from django import template
register = template.Library()

@register.filter(name='add_class')
def add_class(field, css):
    return field.as_widget(attrs={**getattr(field.field.widget, 'attrs', {}), 'class': css})


@register.filter(name='display_sri_estado')
def display_sri_estado(value):
    estado = (value or '').strip().upper()
    if estado in {'AUTORIZADA', 'AUTORIZADO'}:
        return 'AUTORIZADO'
    if estado in {'RECHAZADA', 'RECHAZADO', 'NO_AUTORIZADA', 'NO AUTORIZADA', 'NO_AUTORIZADO', 'NO AUTORIZADO'}:
        return 'NO AUTORIZADO'
    if estado in {'PENDIENTE', 'RECIBIDA', 'ENVIADO', 'BORRADOR', ''}:
        return 'AUTORIZANDO'
    return value or ''

import os

@register.filter(name='mask_filename')
def mask_filename(value):
    if not value:
        return ''
    basename = os.path.basename(str(value))
    name, ext = os.path.splitext(basename)
    if len(name) > 3:
        return f"{name[:3]}***{ext}"
    return basename
