import codecs

code_to_append = """
# ----------------------------- ATRIBUTOS Y CATEGORÍAS -------------------------------
class CategoriaProducto(models.Model):
    empresa = models.ForeignKey('Empresa', on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)

    objects = TenantManager()
    _unsafe_objects = models.Manager()

    def __str__(self):
        return self.nombre

class Atributo(models.Model):
    empresa = models.ForeignKey('Empresa', on_delete=models.CASCADE)
    nombre = models.CharField(max_length=50) # Ej. Color, Talla, Material
    
    objects = TenantManager()
    _unsafe_objects = models.Manager()

    def __str__(self):
        return self.nombre

class AtributoValor(models.Model):
    atributo = models.ForeignKey(Atributo, on_delete=models.CASCADE, related_name='valores')
    valor = models.CharField(max_length=50) # Ej. Rojo, M, Algodón
    
    def __str__(self):
        return f"{self.atributo.nombre}: {self.valor}"

class ProductoAtributo(models.Model):
    producto = models.ForeignKey('Producto', on_delete=models.CASCADE, related_name='atributos')
    atributo = models.ForeignKey(Atributo, on_delete=models.CASCADE)
    valor = models.ForeignKey(AtributoValor, on_delete=models.CASCADE)
    
    class Meta:
        unique_together = ('producto', 'atributo')

    def __str__(self):
        return f"{self.producto.descripcion} - {self.atributo.nombre}: {self.valor.valor}"
"""

with codecs.open('inventario/models.py', 'a', 'utf-8') as f:
    f.write(code_to_append)

print("Apended Atributos to models.py")

# Now add categoria_real to Producto
lines = codecs.open('inventario/models.py', 'r', 'utf-8').readlines()
for i, line in enumerate(lines):
    if "categoria = models.CharField(max_length=20, choices=decisiones)" in line:
        lines.insert(i+1, "    categoria_real = models.ForeignKey('CategoriaProducto', on_delete=models.SET_NULL, null=True, blank=True, help_text='Categoría real del producto')\n")
        break

with codecs.open('inventario/models.py', 'w', 'utf-8') as f:
    f.writelines(lines)
    
print("Added categoria_real to Producto")
