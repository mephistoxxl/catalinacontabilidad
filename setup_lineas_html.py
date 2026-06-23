import os

path_html = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\templates\inventario\producto\agregarProducto.html"

with open(path_html, "r", encoding="utf-8") as f:
    html_content = f.read()

old_html_block = """                        <!-- Categoría -->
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

new_html_block = """                        <!-- Categoría -->
                        <div class="group">
                            <label for="categoria_real" class="block text-xs font-semibold text-gray-700 mb-1">
                                <i class="fa fa-tags text-gray-500 mr-1 text-xs"></i>
                                Categoría
                            </label>
                            {{ form.categoria_real }}
                        </div>

                        <!-- Línea -->
                        <div class="group">
                            <label for="linea" class="block text-xs font-semibold text-gray-700 mb-1">
                                <i class="fa fa-list-ul text-gray-500 mr-1 text-xs"></i>
                                Línea
                            </label>
                            {{ form.linea }}
                        </div>

                        <!-- Unidad de Medida -->
                        <div class="group">
                            <label for="medida_real" class="block text-xs font-semibold text-gray-700 mb-1">
                                <i class="fa fa-balance-scale text-gray-500 mr-1 text-xs"></i>
                                Unidad de Medida
                            </label>
                            {{ form.medida_real }}
                        </div>"""

if "<!-- Línea -->" not in html_content:
    html_content = html_content.replace(old_html_block, new_html_block)
    with open(path_html, "w", encoding="utf-8") as f:
        f.write(html_content)
    print("agregarProducto.html actualizado")
else:
    print("agregarProducto.html ya tenia Linea")
