import codecs

code_to_append = """
# ------------------------------- COMPRAS A PROVEEDORES ------------------------------------------------
class FacturaCompra(models.Model):
    empresa = models.ForeignKey('Empresa', on_delete=models.CASCADE)
    proveedor = models.ForeignKey('Proveedor', on_delete=models.CASCADE)
    fecha_emision = models.DateField(default=timezone.now)
    numero_comprobante = models.CharField(max_length=50)
    bodega_destino = models.ForeignKey('Bodega', on_delete=models.CASCADE)
    subtotal = models.DecimalField(max_digits=12, decimal_places=4, default=0)
    total_iva = models.DecimalField(max_digits=12, decimal_places=4, default=0)
    total = models.DecimalField(max_digits=12, decimal_places=4, default=0)
    observacion = models.TextField(blank=True, null=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    
    objects = TenantManager()
    _unsafe_objects = models.Manager()

    def __str__(self):
        return f"Compra {self.numero_comprobante} - {self.proveedor.razon_social}"

class DetalleFacturaCompra(models.Model):
    factura = models.ForeignKey(FacturaCompra, on_delete=models.CASCADE, related_name='detalles')
    producto = models.ForeignKey('Producto', on_delete=models.CASCADE)
    cantidad = models.DecimalField(max_digits=12, decimal_places=4)
    costo_unitario = models.DecimalField(max_digits=12, decimal_places=4)
    subtotal = models.DecimalField(max_digits=12, decimal_places=4)
    lote_numero = models.CharField(max_length=100, blank=True, null=True)
    lote_caducidad = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.cantidad} x {self.producto.descripcion}"
"""

with codecs.open('inventario/models.py', 'a', 'utf-8') as f:
    f.write(code_to_append)
print("Apended FacturaCompra to models.py")
