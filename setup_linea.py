import os
import re

models_path = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\models.py"

with open(models_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add Linea model after Medida model
medida_str = """    _unsafe_objects = models.Manager()

    def __str__(self):
        if self.descripcion_corta:
            return f"{self.descripcion} ({self.descripcion_corta})"
        return self.descripcion"""

linea_model = """

class Linea(models.Model):
    empresa = models.ForeignKey(
        'Empresa',
        on_delete=models.CASCADE,
        related_name='lineas',
        null=True,
        blank=True
    )
    descripcion = models.CharField(max_length=100)
    descripcion_corta = models.CharField(max_length=20, blank=True, null=True)
    
    objects = TenantManager()
    _unsafe_objects = models.Manager()

    def __str__(self):
        if self.descripcion_corta:
            return f"{self.descripcion} ({self.descripcion_corta})"
        return self.descripcion"""

if "class Linea(" not in content:
    content = content.replace(medida_str, medida_str + linea_model)

# 2. Add linea field to Producto
# Find where medida_real is in Producto model
producto_str = "    medida_real = models.ForeignKey('Medida', on_delete=models.SET_NULL, null=True, blank=True, help_text='Unidad de medida real del producto')"
producto_linea_field = "    linea = models.ForeignKey('Linea', on_delete=models.SET_NULL, null=True, blank=True, help_text='Línea a la que pertenece el producto')"

if "linea =" not in content:
    content = content.replace(producto_str, producto_str + "\n" + producto_linea_field)

with open(models_path, "w", encoding="utf-8") as f:
    f.write(content)

print("models.py actualizado")
