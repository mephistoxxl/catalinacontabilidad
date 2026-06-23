import os

path_forms = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\forms.py"
path_html = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\templates\inventario\producto\agregarProducto.html"

# UPDATE FORMS.PY
with open(path_forms, "r", encoding="utf-8") as f:
    forms_content = f.read()

# Replace fields list
old_fields = "fields = ['codigo', 'codigo_barras', 'descripcion', 'precio', 'precio2', 'categoria', 'categoria_real', 'tiene_inventario', 'maneja_lotes', 'es_kit', 'disponible', 'stock_minimo', 'iva', 'costo_actual', 'imagen']"
new_fields = "fields = ['codigo', 'codigo_barras', 'descripcion', 'precio', 'precio2', 'categoria_real', 'medida_real', 'tiene_inventario', 'maneja_lotes', 'es_kit', 'disponible', 'stock_minimo', 'iva', 'costo_actual', 'imagen']"
forms_content = forms_content.replace(old_fields, new_fields)

# Replace labels
old_labels = """        labels = {
            'descripcion': 'Descripción',"""
new_labels = """        labels = {
            'descripcion': 'Descripción',
            'categoria_real': 'Categoría',
            'medida_real': 'Unidad de Medida',"""
forms_content = forms_content.replace(old_labels, new_labels)

# Replace widgets
old_widgets = """            'categoria': forms.Select(attrs={'class': 'form-control', 'id': 'categoria'}),
            'categoria_real': forms.Select(attrs={'class': 'form-control', 'id': 'categoria_real'}),"""
new_widgets = """            'categoria_real': forms.Select(attrs={'class': 'form-control', 'id': 'categoria_real'}),
            'medida_real': forms.Select(attrs={'class': 'form-control', 'id': 'medida_real'}),"""
forms_content = forms_content.replace(old_widgets, new_widgets)

# Update __init__
old_init = """        if self.empresa:
            self.fields['categoria_real'].queryset = CategoriaProducto.objects.filter(empresa_id=self.empresa.id)
            
        if self.instance.pk:"""
new_init = """        if self.empresa:
            self.fields['categoria_real'].queryset = CategoriaProducto.objects.filter(empresa_id=self.empresa.id)
            from .models import Medida
            self.fields['medida_real'].queryset = Medida.objects.filter(empresa_id=self.empresa.id)
            
        if self.instance.pk:"""
forms_content = forms_content.replace(old_init, new_init)

with open(path_forms, "w", encoding="utf-8") as f:
    f.write(forms_content)

# UPDATE HTML
with open(path_html, "r", encoding="utf-8") as f:
    html_content = f.read()

old_html_block = """                        <!-- Categoría Real -->
                        <div class="group">
                            <label for="categoria_real" class="block text-xs font-semibold text-gray-700 mb-1">
                                <i class="fa fa-tags text-gray-500 mr-1 text-xs"></i>
                                Categoría Real
                            </label>
                            {{ form.categoria_real }}
                        </div>

                        <!-- Unidad de Medida (Antigua Categoría) -->
                        <div class="group">
                            <label for="categoria" class="block text-xs font-semibold text-gray-700 mb-1">
                                <i class="fa fa-balance-scale text-gray-500 mr-1 text-xs"></i>
                                Unidad de Medida
                            </label>
                            {{ form.categoria }}
                        </div>"""

new_html_block = """                        <!-- Categoría -->
                        <div class="group">
                            <label for="categoria_real" class="block text-xs font-semibold text-gray-700 mb-1">
                                <i class="fa fa-tags text-gray-500 mr-1 text-xs"></i>
                                Categoría
                            </label>
                            {{ form.categoria_real }}
                        </div>

                        <!-- Unidad de Medida (Nueva Medida Real) -->
                        <div class="group">
                            <label for="medida_real" class="block text-xs font-semibold text-gray-700 mb-1">
                                <i class="fa fa-balance-scale text-gray-500 mr-1 text-xs"></i>
                                Unidad de Medida
                            </label>
                            {{ form.medida_real }}
                        </div>"""

html_content = html_content.replace(old_html_block, new_html_block)

with open(path_html, "w", encoding="utf-8") as f:
    f.write(html_content)

print("Actualización completada!")
