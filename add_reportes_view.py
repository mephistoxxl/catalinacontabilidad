import codecs

code_to_append = """
# ----------------------------- REPORTES ANALÍTICOS (FASE 4) -------------------------------
from django.db.models import Sum, Count, F, Value
from django.db.models.functions import Coalesce
from datetime import timedelta

class ReportesAnaliticos(LoginRequiredMixin, View):
    login_url = '/inventario/login'

    def get(self, request):
        empresa_id = request.session.get('empresa_activa')
        if not empresa_id:
            messages.error(request, 'Debe seleccionar una empresa activa.')
            return redirect('inventario:panel')

        hoy = timezone.now().date()
        hace_30_dias = hoy - timedelta(days=30)
        hace_6_meses = hoy - timedelta(days=180)

        # 1. Productos Estrella (Más vendidos en los últimos 30 días)
        productos_estrella = (
            DetalleMovimiento.objects.filter(
                empresa_id=empresa_id,
                movimiento__tipo='EGRESO',
                movimiento__motivo='VENTA',
                movimiento__fecha__date__gte=hace_30_dias
            )
            .values('producto__codigo', 'producto__descripcion')
            .annotate(total_vendido=Sum('cantidad'))
            .order_by('-total_vendido')[:10]
        )

        # 2. Stock Muerto (Sin ventas en los últimos 6 meses, pero con stock)
        productos_con_stock = Producto.objects.filter(
            empresa_id=empresa_id,
            tiene_inventario=True,
            disponible__gt=0
        )
        
        productos_vendidos_recientemente = DetalleMovimiento.objects.filter(
            empresa_id=empresa_id,
            movimiento__tipo='EGRESO',
            movimiento__motivo='VENTA',
            movimiento__fecha__date__gte=hace_6_meses
        ).values_list('producto_id', flat=True)

        stock_muerto = productos_con_stock.exclude(id__in=productos_vendidos_recientemente)[:20]

        # 3. Punto de Reorden (Stock <= Stock Mínimo)
        quiebre_stock = Producto.objects.filter(
            empresa_id=empresa_id,
            tiene_inventario=True
        ).annotate(
            stock_actual_val=Coalesce('disponible', Value(0))
        ).filter(
            stock_actual_val__lte=F('stock_minimo'),
            stock_minimo__gt=0
        )

        # 4. Lotes por Vencer (Caducidad <= 30 días)
        fecha_limite_caducidad = hoy + timedelta(days=30)
        lotes_por_vencer = LoteBodega.objects.filter(
            lote__empresa_id=empresa_id,
            stock_actual__gt=0,
            lote__fecha_caducidad__lte=fecha_limite_caducidad
        ).select_related('lote', 'lote__producto', 'bodega').order_by('lote__fecha_caducidad')

        contexto = {
            'productos_estrella': productos_estrella,
            'stock_muerto': stock_muerto,
            'quiebre_stock': quiebre_stock,
            'lotes_por_vencer': lotes_por_vencer,
        }
        
        contexto = complementarContexto(contexto, request.user)
        return render(request, 'inventario/reportes/reportes_analiticos.html', contexto)
"""

with codecs.open('inventario/views.py', 'a', 'utf-8') as f:
    f.write(code_to_append)
print("Apended ReportesAnaliticos to views.py")
