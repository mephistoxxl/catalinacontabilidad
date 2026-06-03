import sys
path = 'inventario/templates/inventario/opciones/facturador_form.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('class="fa fa-', 'class="fas fa-')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print("Replaced successfully")
