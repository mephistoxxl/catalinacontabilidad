import os

sidebar_path = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\templates\inventario\comun\sidebar.html"

with open(sidebar_path, "r", encoding="utf-8") as f:
    sidebar_content = f.read()

old_medida_link = """                            <a href="{% url 'inventario:gestionar_medidas' %}" class="flex items-center w-full px-6 py-4 text-sm hover:bg-gray-100 transition-colors text-black font-medium bg-white">
                                <i class="fa fa-balance-scale w-6"></i>
                                Medidas
                            </a>"""

new_medida_link = """                            <a href="{% url 'inventario:gestionar_medidas' %}" class="flex items-center w-full px-6 py-4 text-sm hover:bg-gray-100 transition-colors text-black font-medium bg-white">
                                <i class="fa fa-balance-scale w-6"></i>
                                Medidas
                            </a>
                            <a href="{% url 'inventario:gestionar_lineas' %}" class="flex items-center w-full px-6 py-4 text-sm hover:bg-gray-100 transition-colors text-black font-medium bg-white">
                                <i class="fa fa-list-ul w-6"></i>
                                Líneas
                            </a>"""

if "gestionar_lineas" not in sidebar_content:
    sidebar_content = sidebar_content.replace(old_medida_link, new_medida_link)
    with open(sidebar_path, "w", encoding="utf-8") as f:
        f.write(sidebar_content)
    print("sidebar.html actualizado")
else:
    print("sidebar ya tenia lineas")
