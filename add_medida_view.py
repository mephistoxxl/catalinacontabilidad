import os

path = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\views.py"

with open(path, "r", encoding="utf-8") as f:
    content = f.read()

view_code = """
# ================= GESTIONAR MEDIDAS =================
class GestionarMedidasView(LoginRequiredMixin, View):
    def get(self, request):
        empresa_id = request.session.get('empresa_activa')
        if not empresa_id:
            return redirect('inventario:panel')
            
        medidas = Medida.objects.filter(empresa_id=empresa_id).order_by('descripcion')
        contexto = complementarContexto({'medidas': medidas}, request.user)
        return render(request, 'inventario/compras/gestionar_medidas.html', contexto)

    def post(self, request):
        empresa_id = request.session.get('empresa_activa')
        accion = request.POST.get('accion')

        try:
            if accion == 'crear':
                descripcion = request.POST.get('descripcion')
                descripcion_corta = request.POST.get('descripcion_corta')
                
                if descripcion and descripcion_corta:
                    Medida.objects.create(
                        empresa_id=empresa_id,
                        descripcion=descripcion.upper(),
                        descripcion_corta=descripcion_corta.upper()
                    )
                    messages.success(request, 'Medida creada exitosamente.')
                else:
                    messages.error(request, 'Todos los campos son obligatorios.')

            elif accion == 'eliminar':
                medida_id = request.POST.get('medida_id')
                medida = Medida.objects.filter(id=medida_id, empresa_id=empresa_id).first()
                if medida:
                    if Producto.objects.filter(empresa_id=empresa_id, medida_real=medida).exists():
                        messages.error(request, 'No se puede eliminar porque existen productos usando esta medida.')
                    else:
                        medida.delete()
                        messages.success(request, 'Medida eliminada correctamente.')

        except Exception as e:
            messages.error(request, f'Error al procesar: {str(e)}')

        return redirect('inventario:gestionar_medidas')
"""

if "class GestionarMedidasView" not in content:
    with open(path, "a", encoding="utf-8") as f:
        f.write(view_code)
    print("GestionarMedidasView added to views.py")
else:
    print("GestionarMedidasView already exists.")
