import codecs

code_to_append = """
# ----------------------------- VISTAS DE CATEGORÍAS Y ATRIBUTOS -------------------------------
from .models import CategoriaProducto, Atributo, AtributoValor, ProductoAtributo
from django.http import JsonResponse
import json

class GestionarCategoriasView(LoginRequiredMixin, View):
    login_url = '/inventario/login'

    def get(self, request):
        empresa_id = request.session.get('empresa_activa')
        categorias = CategoriaProducto.objects.filter(empresa_id=empresa_id)
        contexto = complementarContexto({'categorias': categorias}, request.user)
        return render(request, 'inventario/catalogo/gestionar_categorias.html', contexto)

    def post(self, request):
        empresa_id = request.session.get('empresa_activa')
        accion = request.POST.get('accion')
        
        if accion == 'crear':
            nombre = request.POST.get('nombre')
            descripcion = request.POST.get('descripcion')
            if nombre:
                CategoriaProducto.objects.create(empresa_id=empresa_id, nombre=nombre, descripcion=descripcion)
                messages.success(request, 'Categoría creada exitosamente.')
        elif accion == 'eliminar':
            cat_id = request.POST.get('categoria_id')
            CategoriaProducto.objects.filter(id=cat_id, empresa_id=empresa_id).delete()
            messages.success(request, 'Categoría eliminada.')
            
        return redirect('inventario:gestionar_categorias')

class GestionarAtributosView(LoginRequiredMixin, View):
    login_url = '/inventario/login'

    def get(self, request):
        empresa_id = request.session.get('empresa_activa')
        atributos = Atributo.objects.filter(empresa_id=empresa_id).prefetch_related('valores')
        contexto = complementarContexto({'atributos': atributos}, request.user)
        return render(request, 'inventario/catalogo/gestionar_atributos.html', contexto)

    def post(self, request):
        empresa_id = request.session.get('empresa_activa')
        accion = request.POST.get('accion')

        if accion == 'crear_atributo':
            nombre = request.POST.get('nombre')
            if nombre:
                Atributo.objects.create(empresa_id=empresa_id, nombre=nombre)
                messages.success(request, 'Atributo creado.')
        
        elif accion == 'eliminar_atributo':
            attr_id = request.POST.get('atributo_id')
            Atributo.objects.filter(id=attr_id, empresa_id=empresa_id).delete()
            messages.success(request, 'Atributo eliminado.')
            
        elif accion == 'crear_valor':
            attr_id = request.POST.get('atributo_id')
            valor = request.POST.get('valor')
            if valor and attr_id:
                atributo = Atributo.objects.filter(id=attr_id, empresa_id=empresa_id).first()
                if atributo:
                    AtributoValor.objects.create(atributo=atributo, valor=valor)
                    messages.success(request, 'Valor agregado.')
                    
        elif accion == 'eliminar_valor':
            valor_id = request.POST.get('valor_id')
            AtributoValor.objects.filter(id=valor_id, atributo__empresa_id=empresa_id).delete()
            messages.success(request, 'Valor eliminado.')

        return redirect('inventario:gestionar_atributos')

class ApiObtenerAtributosView(LoginRequiredMixin, View):
    def get(self, request):
        empresa_id = request.session.get('empresa_activa')
        atributos = Atributo.objects.filter(empresa_id=empresa_id)
        data = []
        for attr in atributos:
            data.append({
                'id': attr.id,
                'nombre': attr.nombre,
                'valores': [{'id': v.id, 'valor': v.valor} for v in attr.valores.all()]
            })
        return JsonResponse({'atributos': data})
"""

with codecs.open('inventario/views.py', 'a', 'utf-8') as f:
    f.write(code_to_append)
print("Apended Atributos views to views.py")
