import os

views_path = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\views.py"

with open(views_path, "r", encoding="utf-8") as f:
    content = f.read()

views_code = """
# ==============================================================================
# VISTAS DE TESORERÍA: CUENTAS POR COBRAR (CxC)
# ==============================================================================
from .models import CuentaPorCobrar, AbonoCxC, Cliente
from django.db.models import Sum

class ListarCxCView(LoginRequiredMixin, View):
    def get(self, request):
        empresa_id = request.session.get('empresa_activa')
        if not empresa_id:
            return redirect('inventario:panel')
            
        # Obtener clientes que tienen deudas pendientes
        # Agrupamos por cliente y sumamos el saldo pendiente
        clientes_con_deuda = CuentaPorCobrar._unsafe_objects.filter(
            empresa_id=empresa_id, 
            estado='PENDIENTE'
        ).values(
            'cliente__id', 
            'cliente__nombre_comercial', 
            'cliente__razon_social',
            'cliente__identificacion'
        ).annotate(
            total_deuda=Sum('saldo_pendiente')
        ).order_by('-total_deuda')

        context = complementarContexto({'clientes': clientes_con_deuda}, request.user)
        return render(request, 'inventario/tesoreria/cxc_listar.html', context)

class DetalleCxCView(LoginRequiredMixin, View):
    def get(self, request, cliente_id):
        empresa_id = request.session.get('empresa_activa')
        if not empresa_id:
            return redirect('inventario:panel')
            
        cliente = Cliente.objects.get(id=cliente_id, empresa_id=empresa_id)
        
        # Obtener todas las cuentas por cobrar pendientes del cliente
        cuentas = CuentaPorCobrar._unsafe_objects.filter(
            empresa_id=empresa_id, 
            cliente_id=cliente_id,
            estado='PENDIENTE'
        ).order_by('fecha_emision')
        
        # Calcular totales
        total_adeudado = sum(c.saldo_pendiente for c in cuentas)
        
        context = complementarContexto({
            'cliente': cliente,
            'cuentas': cuentas,
            'total_adeudado': total_adeudado
        }, request.user)
        return render(request, 'inventario/tesoreria/cxc_detalle.html', context)

class RegistrarAbonoCxCView(LoginRequiredMixin, View):
    def post(self, request):
        empresa_id = request.session.get('empresa_activa')
        if not empresa_id:
            return redirect('inventario:panel')
            
        cxc_id = request.POST.get('cxc_id')
        monto_str = request.POST.get('monto')
        metodo_pago = request.POST.get('metodo_pago', 'EFECTIVO')
        referencia = request.POST.get('referencia', '')
        
        try:
            monto = Decimal(str(monto_str).replace(',', '.'))
            if monto <= 0:
                messages.error(request, 'El monto a abonar debe ser mayor a cero.')
                return redirect(request.META.get('HTTP_REFERER', 'inventario:listar_cxc'))
                
            cxc = CuentaPorCobrar._unsafe_objects.get(id=cxc_id, empresa_id=empresa_id)
            
            if monto > cxc.saldo_pendiente:
                messages.error(request, 'El abono no puede ser mayor al saldo pendiente.')
                return redirect('inventario:detalle_cxc', cliente_id=cxc.cliente.id)
                
            # Crear abono
            AbonoCxC.objects.create(
                cxc=cxc,
                monto=monto,
                metodo_pago=metodo_pago,
                referencia=referencia
            )
            
            # Actualizar saldo
            cxc.saldo_pendiente -= monto
            if cxc.saldo_pendiente <= Decimal('0.00'):
                cxc.saldo_pendiente = Decimal('0.00')
                cxc.estado = 'PAGADA'
            cxc.save()
            
            messages.success(request, f'Abono de ${monto} registrado exitosamente.')
            return redirect('inventario:detalle_cxc', cliente_id=cxc.cliente.id)
            
        except Exception as e:
            messages.error(request, f'Error al registrar el abono: {str(e)}')
            return redirect(request.META.get('HTTP_REFERER', 'inventario:listar_cxc'))
"""

if "class ListarCxCView" not in content:
    content += views_code
    with open(views_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Vistas de CxC agregadas a views.py")
else:
    print("Vistas CxC ya existen")
