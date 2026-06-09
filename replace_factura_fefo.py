import codecs

lines = codecs.open('inventario/views.py', 'r', 'utf-8').readlines()

# Find the start of inventory logic
start = -1
end = -1
for i, line in enumerate(lines):
    if '                    # ✅ DESCONTAR INVENTARIO: Solo si el producto tiene_inventario=True' in line:
        start = i
        break

if start != -1:
    for i in range(start, start + 100):
        if '                    # Forzar valores correctos después del save' in lines[i]:
            end = i
            break

if start != -1 and end != -1:
    code_to_insert = """                    # ✅ DESCONTAR INVENTARIO O COMPONENTES (KITS / LOTES)
                    if producto and (getattr(producto, 'tiene_inventario', False) or getattr(producto, 'es_kit', False)):
                        from inventario.models import Bodega, ProductoBodega, MovimientoInventario, DetalleMovimiento, LoteBodega, ComponenteKit
                        from django.utils import timezone
                        
                        bodega_origen = Bodega.objects.filter(empresa=empresa, es_principal=True).first()
                        if not bodega_origen:
                            bodega_origen, _ = Bodega.objects.get_or_create(empresa=empresa, es_principal=True, defaults={'nombre': 'Bodega Principal'})

                        if not movimiento_venta:
                            movimiento_venta = MovimientoInventario.objects.create(
                                empresa=empresa,
                                fecha=timezone.now(),
                                tipo='EGRESO',
                                motivo='VENTA',
                                bodega_origen=bodega_origen,
                                referencia=f"Factura {factura.establecimiento}-{factura.punto_emision}-{factura.secuencia}"
                            )

                        # Función auxiliar para descontar un producto físico
                        def descontar_producto_fisico(prod, cant_descontar):
                            prod_bod, _ = ProductoBodega.objects.get_or_create(empresa=empresa, producto=prod, bodega=bodega_origen, defaults={'stock_actual': prod.disponible or 0})
                            prod_bod.stock_actual -= cant_descontar
                            prod_bod.save()
                            
                            if getattr(prod, 'maneja_lotes', False):
                                # FEFO Logic
                                lotes_disp = LoteBodega.objects.filter(
                                    bodega=bodega_origen,
                                    lote__producto=prod,
                                    stock_actual__gt=0
                                ).select_related('lote').order_by('lote__fecha_caducidad')
                                
                                cant_pendiente = cant_descontar
                                for lb in lotes_disp:
                                    if cant_pendiente <= 0:
                                        break
                                    descuento = min(lb.stock_actual, cant_pendiente)
                                    lb.stock_actual -= descuento
                                    lb.save()
                                    cant_pendiente -= descuento
                                    
                                    DetalleMovimiento.objects.create(
                                        empresa=empresa,
                                        movimiento=movimiento_venta,
                                        producto=prod,
                                        cantidad=descuento,
                                        costo_unitario=prod.costo_actual or Decimal('0.00'),
                                        saldo_posterior=prod_bod.stock_actual,
                                        lote=lb.lote
                                    )
                                # Si sobra cant_pendiente, significa que vendió más lotes de los registrados.
                                # Como es facturación, permitimos stock negativo en el Kárdex general
                                # pero no registramos lote para la diferencia.
                                if cant_pendiente > 0:
                                    DetalleMovimiento.objects.create(
                                        empresa=empresa,
                                        movimiento=movimiento_venta,
                                        producto=prod,
                                        cantidad=cant_pendiente,
                                        costo_unitario=prod.costo_actual or Decimal('0.00'),
                                        saldo_posterior=prod_bod.stock_actual
                                    )
                            else:
                                DetalleMovimiento.objects.create(
                                    empresa=empresa,
                                    movimiento=movimiento_venta,
                                    producto=prod,
                                    cantidad=cant_descontar,
                                    costo_unitario=prod.costo_actual or Decimal('0.00'),
                                    saldo_posterior=prod_bod.stock_actual
                                )
                            
                            if prod.disponible is None:
                                prod.disponible = 0
                            prod.disponible -= cant_descontar
                            prod.save()
                            print(f"   📦 Inventario actualizado en {bodega_origen.nombre}: {prod.codigo} - Stock restante: {prod_bod.stock_actual}")

                        if getattr(producto, 'es_kit', False):
                            # Descontar todos los componentes del kit
                            componentes = ComponenteKit.objects.filter(kit=producto).select_related('producto_hijo')
                            for comp in componentes:
                                cant_componente = cantidad * comp.cantidad
                                if getattr(comp.producto_hijo, 'tiene_inventario', False):
                                    descontar_producto_fisico(comp.producto_hijo, cant_componente)
                            print(f"   🧩 Kit descontado: {producto.codigo}")
                        else:
                            # Producto normal
                            descontar_producto_fisico(producto, cantidad)
                    elif producto:
                        print(f"   ℹ️ Producto {producto.codigo} no controla inventario - no se descuenta")
"""
    del lines[start:end]
    lines.insert(start, code_to_insert + '\n')
    
    codecs.open('inventario/views.py', 'w', 'utf-8').writelines(lines)
    print("Replaced logic successfully!")
else:
    print("Not found bounds")
