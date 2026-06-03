import codecs

code_to_insert = """
# ----------------------------- CONFIGURAR KIT -------------------------------
from django.http import JsonResponse
from .models import ComponenteKit
import json

class ConfigurarKit(LoginRequiredMixin, View):
    def get(self, request, pk):
        empresa_id = request.session.get('empresa_id')
        try:
            kit = Producto.objects.get(pk=pk, empresa_id=empresa_id, es_kit=True)
        except Producto.DoesNotExist:
            messages.error(request, 'El producto no existe o no es un kit.')
            return redirect('inventario:listarProductos')
            
        componentes = ComponenteKit.objects.filter(kit=kit).select_related('producto_hijo')
        productos = Producto.objects.filter(empresa_id=empresa_id, es_kit=False).exclude(pk=kit.pk)
        
        return render(request, 'inventario/producto/configurar_kit.html', {
            'kit': kit,
            'componentes': componentes,
            'productos': productos
        })

    def post(self, request, pk):
        empresa_id = request.session.get('empresa_id')
        try:
            kit = Producto.objects.get(pk=pk, empresa_id=empresa_id, es_kit=True)
        except Producto.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Kit no encontrado.'})

        try:
            data = json.loads(request.body)
            action = data.get('action')
            
            if action == 'add':
                hijo_id = data.get('producto_hijo_id')
                cantidad = data.get('cantidad')
                hijo = Producto.objects.get(pk=hijo_id, empresa_id=empresa_id)
                ComponenteKit.objects.create(kit=kit, producto_hijo=hijo, cantidad=cantidad)
                return JsonResponse({'status': 'success'})
                
            elif action == 'remove':
                componente_id = data.get('componente_id')
                ComponenteKit.objects.filter(pk=componente_id, kit=kit).delete()
                return JsonResponse({'status': 'success'})
                
            return JsonResponse({'status': 'error', 'message': 'Acción inválida.'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})
"""

with codecs.open('inventario/views.py', 'r', encoding='utf-8') as f:
    content = f.read()

content += code_to_insert

with codecs.open('inventario/views.py', 'w', encoding='utf-8') as f:
    f.write(content)
