import os

views_path = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\views.py"

with open(views_path, "r", encoding="utf-8") as f:
    content = f.read()

# I will append the new views at the end of views.py if they don't exist
views_code = """

from .models import Linea

class GestionarLineasView(LoginRequiredMixin, ValidarPlanMixin, RoleRequiredMixin, View):
    roles_requeridos = ['admin', 'administrador', 'subadministrador']
    
    def get(self, request):
        empresa_id = request.session.get('empresa_activa')
        if not empresa_id or not request.user.empresas.filter(id=empresa_id).exists():
            messages.error(request, "No hay una empresa activa seleccionada.")
            return redirect('inventario:panel')
            
        from django.core.paginator import Paginator
        
        lineas_list = Linea._unsafe_objects.filter(empresa_id=empresa_id).order_by('descripcion')
        paginator = Paginator(lineas_list, 7)
        page_number = request.GET.get('page')
        lineas = paginator.get_page(page_number)
            
        contexto = complementarContexto({'lineas': lineas}, request.user)
        return render(request, 'inventario/compras/gestionar_lineas.html', contexto)

    def post(self, request):
        empresa_id = request.session.get('empresa_activa')
        if not empresa_id or not request.user.empresas.filter(id=empresa_id).exists():
            messages.error(request, "No hay una empresa activa seleccionada.")
            return redirect('inventario:panel')

        action = request.POST.get('action')
        
        if action == 'crear':
            descripcion = request.POST.get('descripcion')
            descripcion_corta = request.POST.get('descripcion_corta')
            
            if descripcion:
                Linea.objects.create(
                    empresa_id=empresa_id,
                    descripcion=descripcion.upper(),
                    descripcion_corta=descripcion_corta.upper() if descripcion_corta else ''
                )
                messages.success(request, 'Línea de producto agregada correctamente.')
            else:
                messages.error(request, 'La descripción es obligatoria.')
                
        return redirect('inventario:gestionar_lineas')

@login_required
@role_required('admin', 'administrador', 'subadministrador')
def eliminar_linea(request, id):
    empresa_id = request.session.get('empresa_activa')
    if not empresa_id or not request.user.empresas.filter(id=empresa_id).exists():
        messages.error(request, "No hay una empresa activa seleccionada.")
        return redirect('inventario:panel')
        
    try:
        linea = Linea._unsafe_objects.get(id=id, empresa_id=empresa_id)
        
        # Verificar si hay productos usando esta línea
        if linea.producto_set.exists():
            messages.error(request, 'No se puede eliminar la línea porque está siendo usada por uno o más productos.')
            return redirect('inventario:gestionar_lineas')
            
        linea.delete()
        messages.success(request, 'Línea de producto eliminada correctamente.')
    except Linea.DoesNotExist:
        messages.error(request, 'La línea no existe o no tienes permisos.')
    except Exception as e:
        messages.error(request, f'Ocurrió un error al eliminar: {str(e)}')
        
    return redirect('inventario:gestionar_lineas')
"""

if "GestionarLineasView" not in content:
    content += views_code
    with open(views_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Vistas agregadas a views.py")
else:
    print("Las vistas ya existen en views.py")
