import os

# 1. Update urls.py
urls_path = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\urls.py"
with open(urls_path, "r", encoding="utf-8") as f:
    urls_content = f.read()

if "gestionar_lineas" not in urls_content:
    old_urls = "path('gestionar_medidas/', views.GestionarMedidasView.as_view(), name='gestionar_medidas'),\n    path('eliminar_medida/<int:id>/', views.eliminar_medida, name='eliminar_medida'),"
    new_urls = old_urls + "\n    path('gestionar_lineas/', views.GestionarLineasView.as_view(), name='gestionar_lineas'),\n    path('eliminar_linea/<int:id>/', views.eliminar_linea, name='eliminar_linea'),"
    urls_content = urls_content.replace(old_urls, new_urls)
    with open(urls_path, "w", encoding="utf-8") as f:
        f.write(urls_content)

# 2. Create gestionar_lineas.html
medidas_html_path = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\templates\inventario\compras\gestionar_medidas.html"
lineas_html_path = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\templates\inventario\compras\gestionar_lineas.html"

with open(medidas_html_path, "r", encoding="utf-8") as f:
    html_content = f.read()

# Replace strings to adapt to Lineas
html_content = html_content.replace("Gestión de Medidas", "Gestión de Líneas")
html_content = html_content.replace("Crear Nueva Medida", "Crear Nueva Línea")
html_content = html_content.replace("Ej. CAJA, METRO, GALÓN", "Ej. LÍNEA BLANCA, HERRAMIENTAS")
html_content = html_content.replace("Ej. CJ, MT, GL", "Ej. LB, HR")
html_content = html_content.replace("Crear Medida", "Crear Línea")
html_content = html_content.replace("Lista de Medidas", "Lista de Líneas")
html_content = html_content.replace("medidas", "lineas")
html_content = html_content.replace("medida.", "linea.")
html_content = html_content.replace("eliminar_medida", "eliminar_linea")

with open(lineas_html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

# 3. Update forms.py to include 'linea'
forms_path = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\forms.py"
with open(forms_path, "r", encoding="utf-8") as f:
    forms_content = f.read()

if "'linea'" not in forms_content:
    old_fields = "fields = ['codigo', 'codigo_barras', 'descripcion', 'precio', 'precio2', 'categoria_real', 'medida_real', 'tiene_inventario', 'maneja_lotes', 'es_kit', 'disponible', 'stock_minimo', 'iva', 'costo_actual', 'imagen']"
    new_fields = "fields = ['codigo', 'codigo_barras', 'descripcion', 'precio', 'precio2', 'categoria_real', 'linea', 'medida_real', 'tiene_inventario', 'maneja_lotes', 'es_kit', 'disponible', 'stock_minimo', 'iva', 'costo_actual', 'imagen']"
    forms_content = forms_content.replace(old_fields, new_fields)
    
    old_labels = """        labels = {
            'descripcion': 'Descripción',
            'categoria_real': 'Categoría',
            'medida_real': 'Unidad de Medida',"""
    new_labels = """        labels = {
            'descripcion': 'Descripción',
            'categoria_real': 'Categoría',
            'linea': 'Línea',
            'medida_real': 'Unidad de Medida',"""
    forms_content = forms_content.replace(old_labels, new_labels)
    
    old_widgets = """            'categoria_real': forms.Select(attrs={'class': 'form-control', 'id': 'categoria_real'}),
            'medida_real': forms.Select(attrs={'class': 'form-control', 'id': 'medida_real'}),"""
    new_widgets = """            'categoria_real': forms.Select(attrs={'class': 'form-control', 'id': 'categoria_real'}),
            'linea': forms.Select(attrs={'class': 'form-control', 'id': 'linea'}),
            'medida_real': forms.Select(attrs={'class': 'form-control', 'id': 'medida_real'}),"""
    forms_content = forms_content.replace(old_widgets, new_widgets)
    
    old_init = """        if self.empresa:
            self.fields['categoria_real'].queryset = CategoriaProducto._unsafe_objects.filter(empresa_id=self.empresa.id)
            from .models import Medida
            self.fields['medida_real'].queryset = Medida._unsafe_objects.filter(empresa_id=self.empresa.id)"""
    new_init = """        if self.empresa:
            self.fields['categoria_real'].queryset = CategoriaProducto._unsafe_objects.filter(empresa_id=self.empresa.id)
            from .models import Medida, Linea
            self.fields['linea'].queryset = Linea._unsafe_objects.filter(empresa_id=self.empresa.id)
            self.fields['medida_real'].queryset = Medida._unsafe_objects.filter(empresa_id=self.empresa.id)"""
    forms_content = forms_content.replace(old_init, new_init)
    
    with open(forms_path, "w", encoding="utf-8") as f:
        f.write(forms_content)

print("urls.py, forms.py actualizados y template gestionar_lineas.html creado.")
