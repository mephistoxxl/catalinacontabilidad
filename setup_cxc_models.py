import os

models_path = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\models.py"

with open(models_path, "r", encoding="utf-8") as f:
    content = f.read()

models_code = """
# ==============================================================================
# TESORERÍA: CUENTAS POR COBRAR (CxC)
# ==============================================================================

class CuentaPorCobrar(models.Model):
    ESTADOS = [
        ('PENDIENTE', 'Pendiente'),
        ('PAGADA', 'Pagada'),
        ('ANULADA', 'Anulada'),
    ]

    empresa = models.ForeignKey('Empresa', on_delete=models.CASCADE, related_name='cxc')
    cliente = models.ForeignKey('Cliente', on_delete=models.CASCADE, related_name='cuentas_por_cobrar')
    factura = models.OneToOneField('Factura', on_delete=models.CASCADE, related_name='cxc')
    
    descripcion = models.CharField(max_length=255)
    monto_total = models.DecimalField(max_digits=14, decimal_places=2)
    saldo_pendiente = models.DecimalField(max_digits=14, decimal_places=2)
    
    estado = models.CharField(max_length=20, choices=ESTADOS, default='PENDIENTE')
    fecha_emision = models.DateField(auto_now_add=True)
    fecha_vencimiento = models.DateField(null=True, blank=True)
    
    objects = TenantManager()
    _unsafe_objects = models.Manager()

    def __str__(self):
        return f"CxC - Factura {self.factura.secuencia} - {self.cliente.nombre}"

class AbonoCxC(models.Model):
    METODOS = [
        ('EFECTIVO', 'Efectivo'),
        ('TRANSFERENCIA', 'Transferencia'),
        ('CHEQUE', 'Cheque'),
        ('TARJETA', 'Tarjeta'),
        ('OTRO', 'Otro'),
    ]

    cxc = models.ForeignKey(CuentaPorCobrar, on_delete=models.CASCADE, related_name='abonos')
    caja = models.ForeignKey('Caja', on_delete=models.SET_NULL, null=True, blank=True, related_name='abonos_cxc')
    
    monto = models.DecimalField(max_digits=14, decimal_places=2)
    fecha_pago = models.DateTimeField(auto_now_add=True)
    metodo_pago = models.CharField(max_length=20, choices=METODOS, default='EFECTIVO')
    referencia = models.CharField(max_length=100, blank=True, null=True, help_text="Num comprobante o cheque")
    
    anulado = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Abono ${self.monto} a {self.cxc}"
"""

if "class CuentaPorCobrar" not in content:
    content += models_code
    with open(models_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Modelos CxC agregados a models.py")
else:
    print("Modelos CxC ya existen")
