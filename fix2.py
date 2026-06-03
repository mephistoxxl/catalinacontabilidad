import codecs

with codecs.open('inventario/views.py', 'r', encoding='utf-8') as f:
    content = f.read()

placeholder1 = """class AjusteInventario(LoginRequiredMixin, View):
    login_url = '/inventario/login'
    def get(self, request):
        return HttpResponse('Vista en construccion')"""

placeholder2 = """def descargar_pdf_transferencia(request, pk):
    return HttpResponse('PDF en construccion')"""

new1 = """class AjusteInventario(LoginRequiredMixin, View):
    login_url = '/inventario/login'
    
    def get(self, request):
        empresa_id = request.session.get('empresa_activa')
        if not empresa_id:
            return redirect('inventario:panel')
            
        bodegas = Bodega.objects.filter(empresa_id=empresa_id, activa=True)
        productos = Producto.objects.filter(empresa_id=empresa_id, tiene_inventario=True)
        contexto = complementarContexto({'bodegas': bodegas, 'productos': productos}, request.user)
        return render(request, 'inventario/kardex/ajuste_manual.html', contexto)
        
    def post(self, request):
        empresa_id = request.session.get('empresa_activa')
        bodega_id = request.POST.get('bodega_id')
        producto_id = request.POST.get('producto_id')
        tipo = request.POST.get('tipo')
        cantidad = float(request.POST.get('cantidad', 0))
        motivo = request.POST.get('motivo', 'Ajuste manual')
        
        if cantidad <= 0:
            messages.error(request, 'La cantidad debe ser mayor a cero.')
            return redirect('inventario:ajuste_inventario')
            
        try:
            with transaction.atomic():
                prod_bodega, _ = ProductoBodega.objects.get_or_create(producto_id=producto_id, bodega_id=bodega_id)
                
                if tipo == 'EGRESO' and prod_bodega.stock_actual < cantidad:
                    messages.error(request, f'Stock insuficiente. Disponible: {prod_bodega.stock_actual}')
                    return redirect('inventario:ajuste_inventario')
                    
                mov = MovimientoInventario.objects.create(
                    empresa_id=empresa_id,
                    tipo=tipo,
                    motivo='AJUSTE',
                    referencia=motivo,
                    usuario_responsable=request.user.usuario
                )
                
                if tipo == 'INGRESO':
                    mov.bodega_destino_id = bodega_id
                    prod_bodega.stock_actual += cantidad
                else:
                    mov.bodega_origen_id = bodega_id
                    prod_bodega.stock_actual -= cantidad
                    
                mov.save()
                prod_bodega.save()
                
                producto = Producto.objects.get(id=producto_id)
                costo = producto.costo if hasattr(producto, 'costo') and producto.costo else Decimal('0.00')
                
                DetalleMovimiento.objects.create(
                    movimiento=mov,
                    producto_id=producto_id,
                    cantidad=cantidad,
                    costo_unitario=costo,
                    saldo_posterior=prod_bodega.stock_actual
                )
            messages.success(request, f'Ajuste de {tipo} realizado con exito.')
            return redirect('inventario:visor_kardex')
        except Exception as e:
            messages.error(request, 'Ocurrio un error al procesar el ajuste.')
            return redirect('inventario:ajuste_inventario')"""

new2 = """from xhtml2pdf import pisa
from django.template.loader import get_template
from django.http import HttpResponse
from io import BytesIO
from django.contrib.auth.decorators import login_required

@login_required(login_url='/inventario/login')
def descargar_pdf_transferencia(request, pk):
    empresa_id = request.session.get('empresa_activa')
    movimiento = get_object_or_404(MovimientoInventario, pk=pk, empresa_id=empresa_id, tipo='TRANSFERENCIA')
    detalles = DetalleMovimiento.objects.filter(movimiento=movimiento)
    empresa = Empresa.objects.get(id=empresa_id)
    
    template = get_template('inventario/kardex/pdf_transferencia.html')
    context = {
        'movimiento': movimiento,
        'detalles': detalles,
        'empresa': empresa,
    }
    html = template.render(context)
    result = BytesIO()
    pdf = pisa.pisaDocument(BytesIO(html.encode("UTF-8")), result)
    
    if not pdf.err:
        response = HttpResponse(result.getvalue(), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="transferencia_{movimiento.id}.pdf"'
        return response
    return HttpResponse('Error generando el PDF')"""

content = content.replace(placeholder1, new1)
content = content.replace(placeholder2, new2)

with codecs.open('inventario/views.py', 'w', encoding='utf-8') as f:
    f.write(content)
