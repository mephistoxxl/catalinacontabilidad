import codecs

lines = codecs.open('inventario/views.py', 'r', 'utf-8').readlines()

append_str = """                
                # ✅ Guardar atributos dinámicos
                atributos_json = request.POST.get('atributos_json')
                if atributos_json:
                    try:
                        import json
                        atributos = json.loads(atributos_json)
                        for attr in atributos:
                            ProductoAtributo.objects.create(
                                producto=prod,
                                atributo_id=attr['atributo_id'],
                                valor_id=attr['valor_id']
                            )
                    except Exception as ex:
                        print("Error al guardar atributos: ", ex)
"""

for i, line in enumerate(lines):
    if "prod.save()  # El método save() del modelo calculará precio_iva1 y precio_iva2" in line:
        if "atributos_json = request.POST.get" not in lines[i+2]:
            lines.insert(i+1, append_str)
        break

codecs.open('inventario/views.py', 'w', 'utf-8').writelines(lines)
print("Updated views.py correctly")
