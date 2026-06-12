import codecs

with codecs.open('inventario/views.py', 'r', 'utf-8') as f:
    content = f.read()

old_logic = '''                subtotal_general = Decimal('0')
                
                movimiento_ingreso = MovimientoInventario.objects.create(
                    empresa_id=empresa_id,
                    fecha=timezone.now(),
                    tipo='INGRESO',
                    motivo='COMPRA',
                    usuario=request.user,
                    bodega_destino=bodega,
                    referencia=f"Compra {numero_comprobante}"
                )

                for idx, prod_id in enumerate(productos_ids):
                    producto = Producto.objects.get(id=prod_id, empresa_id=empresa_id)
                    cantidad = Decimal(cantidades[idx])
                    costo_unit = Decimal(costos[idx])
                    subtotal_linea = cantidad * costo_unit
                    
                    lote_num = lotes[idx].strip() if idx < len(lotes) and lotes[idx].strip() else None
                    caduc_str = caducidades[idx].strip() if idx < len(caducidades) and caducidades[idx].strip() else None
                    
                    # 1. Guardar detalle
                    DetalleFacturaCompra.objects.create(
                        factura=factura,
                        producto=producto,
                        cantidad=cantidad,
                        costo_unitario=costo_unit,
                        subtotal=subtotal_linea,
                        lote_numero=lote_num,
                        lote_caducidad=caduc_str
                    )
                    
                    subtotal_general += subtotal_linea
                    
                    # 2. Actualizar stock y costo si tiene inventario
                    if getattr(producto, 'tiene_inventario', False):
                        prod_bod, _ = ProductoBodega.objects.get_or_create(empresa_id=empresa_id, producto=producto, bodega=bodega, defaults={'stock_actual': 0})
                        prod_bod.stock_actual += cantidad
                        prod_bod.save()
                        
                        # Actualizar el costo del producto al nuevo costo de compra (costo de reposición)
                        producto.costo_actual = costo_unit
                        
                        if producto.disponible is None:
                            producto.disponible = 0
                        producto.disponible += cantidad
                        producto.save()
                        
                        lote_obj = None
                        if getattr(producto, 'maneja_lotes', False):
                            if not lote_num or not caduc_str:
                                raise Exception(f"El producto {producto.descripcion} requiere lote y fecha de caducidad.")
                            lote_obj, _ = Lote.objects.get_or_create(
                                empresa_id=empresa_id,
                                producto=producto,
                                numero_lote=lote_num,
                                defaults={'fecha_caducidad': caduc_str}
                            )
                            lote_bodega, _ = LoteBodega.objects.get_or_create(
                                lote=lote_obj,
                                bodega=bodega,
                                defaults={'stock_actual': 0}
                            )
                            lote_bodega.stock_actual += cantidad
                            lote_bodega.save()

                        DetalleMovimiento.objects.create(
                            empresa_id=empresa_id,
                            movimiento=movimiento_ingreso,
                            producto=producto,
                            cantidad=cantidad,
                            costo_unitario=costo_unit,
                            saldo_posterior=prod_bod.stock_actual,
                            lote=lote_obj
                        )
                
                # Actualizar totales
                factura.subtotal = subtotal_general
                factura.total = subtotal_general
                factura.save()'''

new_logic = '''                subtotal_general = Decimal('0')
                total_iva_general = Decimal('0')
                
                movimiento_ingreso = MovimientoInventario.objects.create(
                    empresa_id=empresa_id,
                    fecha=timezone.now(),
                    tipo='INGRESO',
                    motivo='COMPRA',
                    usuario=request.user,
                    bodega_destino=bodega,
                    referencia=f"Compra {numero_comprobante}"
                )

                for idx, prod_id in enumerate(productos_ids):
                    producto = Producto.objects.get(id=prod_id, empresa_id=empresa_id)
                    cantidad = Decimal(cantidades[idx])
                    costo_unit = Decimal(costos[idx])
                    subtotal_linea = cantidad * costo_unit
                    
                    # Cálculo de IVA
                    iva_linea = producto.calcular_iva_valor(subtotal_linea)
                    total_iva_general += iva_linea
                    
                    lote_num = lotes[idx].strip() if idx < len(lotes) and lotes[idx].strip() else None
                    caduc_str = caducidades[idx].strip() if idx < len(caducidades) and caducidades[idx].strip() else None
                    
                    # 1. Guardar detalle
                    DetalleFacturaCompra.objects.create(
                        factura=factura,
                        producto=producto,
                        cantidad=cantidad,
                        costo_unitario=costo_unit,
                        subtotal=subtotal_linea,
                        lote_numero=lote_num,
                        lote_caducidad=caduc_str
                    )
                    
                    subtotal_general += subtotal_linea
                    
                    # 2. Actualizar stock y costo si tiene inventario
                    if getattr(producto, 'tiene_inventario', False):
                        prod_bod, _ = ProductoBodega.objects.get_or_create(empresa_id=empresa_id, producto=producto, bodega=bodega, defaults={'stock_actual': 0})
                        prod_bod.stock_actual += cantidad
                        prod_bod.save()
                        
                        # Cálculo de Costo Promedio Ponderado
                        stock_anterior = Decimal(str(producto.disponible or 0))
                        costo_anterior = Decimal(str(producto.costo_actual or 0))
                        valor_actual = stock_anterior * costo_anterior
                        valor_nuevo = cantidad * costo_unit
                        nuevo_stock = stock_anterior + cantidad
                        
                        if nuevo_stock > 0:
                            nuevo_costo_promedio = (valor_actual + valor_nuevo) / nuevo_stock
                        else:
                            nuevo_costo_promedio = costo_unit
                            
                        producto.costo_actual = nuevo_costo_promedio
                        producto.costo_ultima_compra = costo_unit
                        producto.disponible = int(nuevo_stock)
                        producto.save()
                        
                        lote_obj = None
                        if getattr(producto, 'maneja_lotes', False):
                            if not lote_num or not caduc_str:
                                raise Exception(f"El producto {producto.descripcion} requiere lote y fecha de caducidad.")
                            lote_obj, _ = Lote.objects.get_or_create(
                                empresa_id=empresa_id,
                                producto=producto,
                                numero_lote=lote_num,
                                defaults={'fecha_caducidad': caduc_str}
                            )
                            lote_bodega, _ = LoteBodega.objects.get_or_create(
                                lote=lote_obj,
                                bodega=bodega,
                                defaults={'stock_actual': 0}
                            )
                            lote_bodega.stock_actual += cantidad
                            lote_bodega.save()

                        DetalleMovimiento.objects.create(
                            empresa_id=empresa_id,
                            movimiento=movimiento_ingreso,
                            producto=producto,
                            cantidad=cantidad,
                            costo_unitario=costo_unit,
                            saldo_posterior=prod_bod.stock_actual,
                            lote=lote_obj
                        )
                
                # Actualizar totales
                factura.subtotal = subtotal_general
                factura.total_iva = total_iva_general
                factura.total = subtotal_general + total_iva_general
                factura.save()'''

# Fix line endings
old_logic = old_logic.replace('\n', '\r\n')
new_logic = new_logic.replace('\n', '\r\n')

if old_logic in content:
    content = content.replace(old_logic, new_logic)
    with codecs.open('inventario/views.py', 'w', 'utf-8') as f:
        f.write(content)
    print('Views updated successfully.')
else:
    print('Old logic not found!')
    # Tratar con \n en vez de \r\n
    old_logic_unix = old_logic.replace('\r\n', '\n')
    if old_logic_unix in content:
        content = content.replace(old_logic_unix, new_logic.replace('\r\n', '\n'))
        with codecs.open('inventario/views.py', 'w', 'utf-8') as f:
            f.write(content)
        print('Views updated successfully (Unix line endings).')
    else:
        print('Still not found!')
