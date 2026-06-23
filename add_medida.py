import os

path = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\models.py"

with open(path, "r", encoding="utf-8") as f:
    content = f.read()

medida_class = """
class Medida(models.Model):
    empresa = models.ForeignKey(
        'Empresa',
        on_delete=models.CASCADE,
        related_name='medidas',
        null=True,
        blank=True
    )
    descripcion = models.CharField(max_length=100)
    descripcion_corta = models.CharField(max_length=20)
    
    objects = TenantManager()
    _unsafe_objects = models.Manager()

    def __str__(self):
        return f"{self.descripcion} ({self.descripcion_corta})"
"""

if "class Medida(" not in content:
    content = content.replace("class CategoriaProducto(models.Model):", medida_class + "\nclass CategoriaProducto(models.Model):")

if "medida_real =" not in content:
    content = content.replace(
        "categoria_real = models.ForeignKey('CategoriaProducto', on_delete=models.SET_NULL, null=True, blank=True, help_text='Categoría real del producto')\n",
        "categoria_real = models.ForeignKey('CategoriaProducto', on_delete=models.SET_NULL, null=True, blank=True, help_text='Categoría real del producto')\n    medida_real = models.ForeignKey('Medida', on_delete=models.SET_NULL, null=True, blank=True, help_text='Unidad de medida real del producto')\n"
    )

with open(path, "w", encoding="utf-8") as f:
    f.write(content)

print("Modificaciones en models.py completadas.")
