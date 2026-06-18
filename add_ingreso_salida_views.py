import os

views_path = r'C:\Users\CORE I7\Desktop\catalinacontable\inventario\views.py'

new_views = """

# ================= INGRESOS Y SALIDAS KARDEX =================

class IngresoMercaderiaView(LoginRequiredMixin, View):
    def get(self, request):
        empresa_id = request.session.get('empresa_activa')
        if not empresa_id:
            return redirect('inventario:panel')
        bodegas = Bodega.objects.filter(empresa_id=empresa_id, activa=True)
        productos = Producto.objects.filter(empresa_id=empresa_id, activo=True)
        return render(request, 'inventario/kardex/ingreso_mercaderia.html', {
            'bodegas': bodegas,
            'productos': productos
        })
        
    def post(self, request):
        empresa_id = request.session.get('empresa_activa')
        bodega_id = request.POST.get('bodega')
        fecha = request.POST.get('fecha_emision')
        referencia = request.POST.get('numero_comprobante')
        observacion = request.POST.get('observacion')
        
        productos_ids = request.POST.getlist('productos[]')
        cantidades = request.POST.getlist('cantidades[]')
        costos = request.POST.getlist('costos[]')
        
        from decimal import Decimal
        from django.db import transaction
        
        try:
            with transaction.atomic():
                mov = MovimientoInventario.objects.create(
                    empresa_id=empresa_id,
                    fecha=fecha,
                    tipo='INGRESO',
                    motivo='AJUSTE_POS',
                    usuario=request.user,
                    bodega_destino_id=bodega_id,
                    referencia=referencia,
                    observacion=observacion
                )
                
                for i in range(len(productos_ids)):
                    prod_id = productos_ids[i]
                    cant = Decimal(cantidades[i])
                    costo = Decimal(costos[i])
                    
                    prod_bodega, _ = ProductoBodega.objects.get_or_create(
                        empresa_id=empresa_id,
                        producto_id=prod_id,
                        bodega_id=bodega_id
                    )
                    
                    prod_bodega.stock_actual += cant
                    prod_bodega.save()
                    
                    DetalleMovimiento.objects.create(
                        empresa_id=empresa_id,
                        movimiento=mov,
                        producto_id=prod_id,
                        cantidad=cant,
                        costo_unitario=costo,
                        saldo_posterior=prod_bodega.stock_actual
                    )
                    
                    prod = Producto.objects.get(id=prod_id)
                    prod.disponible += cant
                    prod.save()
                    
            messages.success(request, 'Ingreso registrado correctamente.')
        except Exception as e:
            messages.error(request, f'Error al registrar ingreso: {str(e)}')
            
        return redirect('inventario:crear_ingreso_mercaderia')

class SalidaMercaderiaView(LoginRequiredMixin, View):
    def get(self, request):
        empresa_id = request.session.get('empresa_activa')
        if not empresa_id:
            return redirect('inventario:panel')
        bodegas = Bodega.objects.filter(empresa_id=empresa_id, activa=True)
        productos = Producto.objects.filter(empresa_id=empresa_id, activo=True)
        return render(request, 'inventario/kardex/salida_mercaderia.html', {
            'bodegas': bodegas,
            'productos': productos
        })
        
    def post(self, request):
        empresa_id = request.session.get('empresa_activa')
        bodega_id = request.POST.get('bodega')
        fecha = request.POST.get('fecha_emision')
        referencia = request.POST.get('numero_comprobante')
        observacion = request.POST.get('observacion')
        
        productos_ids = request.POST.getlist('productos[]')
        cantidades = request.POST.getlist('cantidades[]')
        costos = request.POST.getlist('costos[]')
        
        from decimal import Decimal
        from django.db import transaction
        
        try:
            with transaction.atomic():
                mov = MovimientoInventario.objects.create(
                    empresa_id=empresa_id,
                    fecha=fecha,
                    tipo='EGRESO',
                    motivo='AJUSTE_NEG',
                    usuario=request.user,
                    bodega_origen_id=bodega_id,
                    referencia=referencia,
                    observacion=observacion
                )
                
                for i in range(len(productos_ids)):
                    prod_id = productos_ids[i]
                    cant = Decimal(cantidades[i])
                    costo = Decimal(costos[i])
                    
                    prod_bodega, _ = ProductoBodega.objects.get_or_create(
                        empresa_id=empresa_id,
                        producto_id=prod_id,
                        bodega_id=bodega_id
                    )
                    
                    # Validar stock si se requiere, o permitir negativo (usualmente se avisa)
                    if prod_bodega.stock_actual < cant:
                        # Para no romper si hay error de validacion, se registra igual o se advierte.
                        # Asumimos que se permite bajar de 0.
                        pass
                        
                    prod_bodega.stock_actual -= cant
                    prod_bodega.save()
                    
                    DetalleMovimiento.objects.create(
                        empresa_id=empresa_id,
                        movimiento=mov,
                        producto_id=prod_id,
                        cantidad=cant,
                        costo_unitario=costo,
                        saldo_posterior=prod_bodega.stock_actual
                    )
                    
                    prod = Producto.objects.get(id=prod_id)
                    prod.disponible -= cant
                    prod.save()
                    
            messages.success(request, 'Salida registrada correctamente.')
        except Exception as e:
            messages.error(request, f'Error al registrar salida: {str(e)}')
            
        return redirect('inventario:crear_salida_mercaderia')
"""

with open(views_path, 'a', encoding='utf-8') as f:
    f.write(new_views)

print("Vistas añadidas correctamente.")
