import os

views_path = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\views.py"

codigo_nuevo = """
# ================= REPORTE DE UTILIDADES =================
from django.db.models import Sum
from datetime import date

class ReporteUtilidadesView(LoginRequiredMixin, View):
    def get(self, request):
        empresa_id = request.session.get('empresa_activa')
        if not empresa_id:
            return redirect('inventario:panel')
            
        desde = request.GET.get('desde')
        hasta = request.GET.get('hasta')
        
        hoy = date.today()
        if not desde:
            desde = hoy.replace(day=1).strftime('%Y-%m-%d')
        if not hasta:
            hasta = hoy.strftime('%Y-%m-%d')
            
        # Agrupamos por producto basándonos en los Detalles de Facturas de Venta
        detalles = DetalleFactura.objects.filter(
            factura__empresa_id=empresa_id,
            factura__fecha_emision__range=[desde, hasta],
            producto__isnull=False
        ).values('producto__id', 'producto__codigo', 'producto__descripcion', 'producto__costo_actual').annotate(
            cant_vendida=Sum('cantidad'),
            ventas_netas=Sum('sub_total') # Subtotal es antes de IVA, ganancia real bruta
        ).order_by('-ventas_netas')
        
        resultados = []
        total_ventas = 0
        total_costos = 0
        
        for d in detalles:
            costo_unitario = d['producto__costo_actual'] or 0
            cant = d['cant_vendida'] or 0
            costo_total = costo_unitario * cant
            ventas = d['ventas_netas'] or 0
            
            ganancia = ventas - costo_total
            margen = (ganancia / ventas * 100) if ventas > 0 else 0
            
            resultados.append({
                'codigo': d['producto__codigo'],
                'descripcion': d['producto__descripcion'],
                'cantidad': cant,
                'costo_unitario': costo_unitario,
                'ventas': ventas,
                'costos': costo_total,
                'ganancia': ganancia,
                'margen': margen
            })
            total_ventas += ventas
            total_costos += costo_total
            
        total_ganancia = total_ventas - total_costos
        margen_global = (total_ganancia / total_ventas * 100) if total_ventas > 0 else 0
            
        contexto = {
            'desde': desde,
            'hasta': hasta,
            'resultados': resultados,
            'total_ventas': total_ventas,
            'total_costos': total_costos,
            'total_ganancia': total_ganancia,
            'margen_global': margen_global
        }
        
        contexto = complementarContexto(contexto, request.user)
        return render(request, 'inventario/reportes/utilidades.html', contexto)
"""

with open(views_path, 'a', encoding='utf-8') as f:
    f.write(codigo_nuevo)

print("Reporte de Utilidades añadido a views.py")
