import codecs

code_to_insert = """class AjusteInventario(LoginRequiredMixin, View):
    login_url = '/inventario/login'
    
    def get(self, request):
        empresa_id = request.session.get('empresa_id')
        bodegas = Bodega.objects.filter(empresa_id=empresa_id)
        productos = Producto.objects.filter(empresa_id=empresa_id, tiene_inventario=True)
        return render(request, 'inventario/kardex/ajuste_manual.html', {
            'bodegas': bodegas,
            'productos': productos
        })
        
    def post(self, request):
        empresa_id = request.session.get('empresa_id')
        tipo = request.POST.get('tipo')
        bodega_id = request.POST.get('bodega_id')
        producto_id = request.POST.get('producto_id')
        cantidad = Decimal(request.POST.get('cantidad', '0'))
        motivo = request.POST.get('motivo')
        numero_lote = request.POST.get('numero_lote')
        fecha_caducidad = request.POST.get('fecha_caducidad')

        try:
            with transaction.atomic():
                bodega = Bodega.objects.get(id=bodega_id, empresa_id=empresa_id)
                producto = Producto.objects.get(id=producto_id, empresa_id=empresa_id)
                
                # Fetch or create ProductoBodega
                prod_bodega, created = ProductoBodega.objects.get_or_create(
                    producto=producto,
                    bodega=bodega,
                    defaults={'stock_actual': 0}
                )

                if tipo == 'INGRESO':
                    # Incrementar stock
                    prod_bodega.stock_actual += cantidad
                    prod_bodega.save()
                    
                    mov = MovimientoInventario.objects.create(
                        empresa_id=empresa_id,
                        tipo='INGRESO',
                        motivo='AJUSTE_POS',
                        usuario=request.user,
                        bodega_destino=bodega,
                        observacion=motivo
                    )
                    
                    # Logica de Lotes
                    lote_obj = None
                    if producto.maneja_lotes:
                        if not numero_lote or not fecha_caducidad:
                            raise Exception("Número de lote y fecha de caducidad son obligatorios para este producto.")
                        lote_obj, _ = Lote.objects.get_or_create(
                            empresa_id=empresa_id,
                            producto=producto,
                            numero_lote=numero_lote,
                            defaults={'fecha_caducidad': fecha_caducidad}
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
                        movimiento=mov,
                        producto=producto,
                        cantidad=cantidad,
                        costo_unitario=producto.costo_actual or 0,
                        saldo_posterior=prod_bodega.stock_actual,
                        lote=lote_obj
                    )
                    
                elif tipo == 'EGRESO':
                    if prod_bodega.stock_actual < cantidad:
                        raise Exception(f"Stock insuficiente. Disponible: {prod_bodega.stock_actual}")
                    
                    prod_bodega.stock_actual -= cantidad
                    prod_bodega.save()
                    
                    mov = MovimientoInventario.objects.create(
                        empresa_id=empresa_id,
                        tipo='EGRESO',
                        motivo='AJUSTE_NEG',
                        usuario=request.user,
                        bodega_origen=bodega,
                        observacion=motivo
                    )
                    
                    if producto.maneja_lotes:
                        # FEFO Logic
                        lotes_disponibles = LoteBodega.objects.filter(
                            bodega=bodega,
                            lote__producto=producto,
                            stock_actual__gt=0
                        ).select_related('lote').order_by('lote__fecha_caducidad')
                        
                        cantidad_por_descontar = cantidad
                        for lb in lotes_disponibles:
                            if cantidad_por_descontar <= 0:
                                break
                            descuento = min(lb.stock_actual, cantidad_por_descontar)
                            lb.stock_actual -= descuento
                            lb.save()
                            cantidad_por_descontar -= descuento
                            
                            DetalleMovimiento.objects.create(
                                empresa_id=empresa_id,
                                movimiento=mov,
                                producto=producto,
                                cantidad=descuento,
                                costo_unitario=producto.costo_actual or 0,
                                saldo_posterior=prod_bodega.stock_actual,
                                lote=lb.lote
                            )
                        if cantidad_por_descontar > 0:
                            raise Exception("No hay suficientes lotes con stock para cubrir la cantidad solicitada.")
                    else:
                        DetalleMovimiento.objects.create(
                            empresa_id=empresa_id,
                            movimiento=mov,
                            producto=producto,
                            cantidad=cantidad,
                            costo_unitario=producto.costo_actual or 0,
                            saldo_posterior=prod_bodega.stock_actual
                        )

                messages.success(request, 'Ajuste de inventario registrado correctamente.')
                return redirect('inventario:ajuste_inventario')
                
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
            return redirect('inventario:ajuste_inventario')
"""

lines = codecs.open('inventario/views.py', 'r', 'utf-8').readlines()
start = -1
for i, line in enumerate(lines):
    if 'class AjusteInventario(LoginRequiredMixin, View):' in line:
        start = i
        break

if start != -1:
    # remove old lines
    del lines[start:start+4]
    
    # insert new code
    lines.insert(start, code_to_insert + "\n")
    
    codecs.open('inventario/views.py', 'w', 'utf-8').writelines(lines)
    print("Replaced AjusteInventario successfully.")
else:
    print("Could not find AjusteInventario class.")
