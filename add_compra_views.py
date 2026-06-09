import codecs

code_to_append = """
# ----------------------------- MÓDULO FACTURAS DE COMPRA -------------------------------
from .models import FacturaCompra, DetalleFacturaCompra, Proveedor
from decimal import Decimal
from django.db import transaction

class ListarFacturasCompraView(LoginRequiredMixin, View):
    login_url = '/inventario/login'

    def get(self, request):
        empresa_id = request.session.get('empresa_activa')
        if not empresa_id:
            return redirect('inventario:panel')

        compras = FacturaCompra.objects.filter(empresa_id=empresa_id).order_by('-fecha_registro')
        contexto = complementarContexto({'compras': compras}, request.user)
        return render(request, 'inventario/compras/listar_compras.html', contexto)

class RegistrarFacturaCompraView(LoginRequiredMixin, View):
    login_url = '/inventario/login'

    def get(self, request):
        empresa_id = request.session.get('empresa_activa')
        if not empresa_id:
            return redirect('inventario:panel')

        proveedores = Proveedor.objects.filter(empresa_id=empresa_id)
        bodegas = Bodega.objects.filter(empresa_id=empresa_id)
        productos = Producto.objects.filter(empresa_id=empresa_id, tiene_inventario=True)
        
        contexto = {
            'proveedores': proveedores,
            'bodegas': bodegas,
            'productos': productos,
        }
        contexto = complementarContexto(contexto, request.user)
        return render(request, 'inventario/compras/registrar_compra.html', contexto)

    def post(self, request):
        try:
            empresa_id = request.session.get('empresa_activa')
            proveedor_id = request.POST.get('proveedor')
            bodega_id = request.POST.get('bodega')
            fecha_emision = request.POST.get('fecha_emision')
            numero_comprobante = request.POST.get('numero_comprobante')
            observacion = request.POST.get('observacion', '')

            # Arrays del detalle
            productos_ids = request.POST.getlist('productos[]')
            cantidades = request.POST.getlist('cantidades[]')
            costos = request.POST.getlist('costos[]')
            lotes = request.POST.getlist('lotes[]')
            caducidades = request.POST.getlist('caducidades[]')
            
            with transaction.atomic():
                proveedor = Proveedor.objects.get(id=proveedor_id, empresa_id=empresa_id)
                bodega = Bodega.objects.get(id=bodega_id, empresa_id=empresa_id)
                
                factura = FacturaCompra.objects.create(
                    empresa_id=empresa_id,
                    proveedor=proveedor,
                    fecha_emision=fecha_emision,
                    numero_comprobante=numero_comprobante,
                    bodega_destino=bodega,
                    observacion=observacion,
                    subtotal=Decimal('0'),
                    total_iva=Decimal('0'),
                    total=Decimal('0')
                )
                
                subtotal_general = Decimal('0')
                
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
                factura.save()
                
                messages.success(request, f'Factura de compra {numero_comprobante} registrada exitosamente.')
                return redirect('inventario:listar_compras')
                
        except Exception as e:
            messages.error(request, f'Error al registrar la compra: {str(e)}')
            return redirect('inventario:registrar_compra')
"""

with codecs.open('inventario/views.py', 'a', 'utf-8') as f:
    f.write(code_to_append)
print("Apended Compras views to views.py")
