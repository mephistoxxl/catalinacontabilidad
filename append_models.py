import codecs

code_to_insert = """
# ------------------------------- LOTE DE CADUCIDAD ------------------------------------------------
class Lote(models.Model):
    empresa = models.ForeignKey('Empresa', on_delete=models.CASCADE)
    producto = models.ForeignKey('Producto', on_delete=models.CASCADE, related_name='lotes')
    numero_lote = models.CharField(max_length=100)
    fecha_caducidad = models.DateField()
    fecha_elaboracion = models.DateField(null=True, blank=True)
    activo = models.BooleanField(default=True)
    
    objects = TenantManager()
    _unsafe_objects = models.Manager()

    def __str__(self):
        return f"Lote {self.numero_lote} ({self.producto.descripcion})"

class LoteBodega(models.Model):
    lote = models.ForeignKey(Lote, on_delete=models.CASCADE, related_name='existencias')
    bodega = models.ForeignKey('Bodega', on_delete=models.CASCADE)
    stock_actual = models.DecimalField(max_digits=12, decimal_places=4, default=0)

    def __str__(self):
        return f"{self.lote.numero_lote} en {self.bodega.nombre}: {self.stock_actual}"

# ------------------------------- KITS Y RECETAS ------------------------------------------------
class ComponenteKit(models.Model):
    kit = models.ForeignKey('Producto', on_delete=models.CASCADE, related_name='componentes')
    producto_hijo = models.ForeignKey('Producto', on_delete=models.CASCADE, related_name='es_componente_de')
    cantidad = models.DecimalField(max_digits=10, decimal_places=4)

    def __str__(self):
        return f"{self.cantidad} x {self.producto_hijo.descripcion} (en {self.kit.descripcion})"

"""

with codecs.open('inventario/models.py', 'r', encoding='utf-8') as f:
    content = f.read()

target = "# Importar modelos de planes"
if target in content:
    content = content.replace(target, code_to_insert + target)
else:
    content += code_to_insert

with codecs.open('inventario/models.py', 'w', encoding='utf-8') as f:
    f.write(content)
