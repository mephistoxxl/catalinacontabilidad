import os

base_dir = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\templates\inventario\compras"
html_content = """{% extends "inventario/comun/base.html" %}
{% load static %}

{% block title %}Gestionar Medidas{% endblock %}

{% block content %}
<div class="p-4 md:p-6 max-w-7xl mx-auto">
    <div class="flex justify-between items-center mb-4">
        <div>
            <h1 class="text-xl font-bold text-gray-800 tracking-tight">Gestión de Medidas</h1>
            <p class="text-xs text-gray-500 mt-1">Crea unidades de medida como "Saco", "Quintal" o "Caja".</p>
        </div>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-4 gap-6">
        
        <!-- Crear Medida -->
        <div class="md:col-span-1">
            <div class="bg-white rounded-lg shadow border border-gray-200 p-4 sticky top-4">
                <h3 class="text-sm font-bold text-gray-800 border-b border-gray-200 pb-2 mb-4">Nueva Medida</h3>
                <form method="POST" action="{% url 'inventario:gestionar_medidas' %}">
                    {% csrf_token %}
                    <input type="hidden" name="accion" value="crear">
                    
                    <div class="space-y-4">
                        <div>
                            <label class="block text-xs font-semibold text-gray-700 mb-1">Descripción</label>
                            <input type="text" name="descripcion" required placeholder="Ej. QUINTAL" class="w-full border-gray-300 rounded-md shadow-sm focus:border-gray-800 focus:ring-gray-800 text-sm text-gray-800 p-2 border transition-colors uppercase">
                        </div>
                        <div>
                            <label class="block text-xs font-semibold text-gray-700 mb-1">Descripción Corta</label>
                            <input type="text" name="descripcion_corta" required placeholder="Ej. QQ" class="w-full border-gray-300 rounded-md shadow-sm focus:border-gray-800 focus:ring-gray-800 text-sm text-gray-800 p-2 border transition-colors uppercase">
                        </div>
                        <button type="submit" class="w-full inline-flex items-center justify-center px-4 py-2 bg-gray-800 text-white text-sm font-medium rounded-lg hover:bg-gray-900 focus:outline-none focus:ring-2 focus:ring-gray-600 focus:ring-offset-2 transition-all duration-200 shadow-sm">
                            <i class="fa fa-plus mr-2"></i> Crear Medida
                        </button>
                    </div>
                </form>
            </div>
        </div>

        <!-- Lista de Medidas -->
        <div class="md:col-span-3 space-y-3">
            <div class="bg-white rounded-lg shadow border border-gray-200 overflow-hidden">
                <div class="bg-gray-50 px-5 py-3 border-b border-gray-200 flex justify-between items-center">
                    <h3 class="text-sm font-bold text-gray-800">
                        <i class="fa fa-balance-scale text-gray-500 mr-2"></i>Medidas Existentes
                    </h3>
                </div>
                
                <div class="overflow-x-auto">
                    <table class="w-full text-left border-collapse">
                        <thead>
                            <tr class="border-b border-gray-200 text-xs text-gray-500 uppercase tracking-wider bg-white">
                                <th class="px-5 py-3 font-semibold w-16 text-center">ID</th>
                                <th class="px-5 py-3 font-semibold">Descripción</th>
                                <th class="px-5 py-3 font-semibold">Desc. Corta</th>
                                <th class="px-5 py-3 font-semibold text-center w-24">Acciones</th>
                            </tr>
                        </thead>
                        <tbody class="text-sm divide-y divide-gray-100">
                            {% for m in medidas %}
                            <tr class="hover:bg-gray-50 transition-colors">
                                <td class="px-5 py-3 text-center text-gray-500 font-mono text-xs">{{ m.id }}</td>
                                <td class="px-5 py-3 font-medium text-gray-800">{{ m.descripcion }}</td>
                                <td class="px-5 py-3 text-gray-600">{{ m.descripcion_corta }}</td>
                                <td class="px-5 py-3 text-center">
                                    <form method="POST" action="{% url 'inventario:gestionar_medidas' %}" onsubmit="return confirm('¿Estás seguro de eliminar esta medida?');" class="inline">
                                        {% csrf_token %}
                                        <input type="hidden" name="accion" value="eliminar">
                                        <input type="hidden" name="medida_id" value="{{ m.id }}">
                                        <button type="submit" class="text-gray-400 hover:text-red-600 focus:outline-none transition-colors" title="Eliminar">
                                            <i class="fa fa-trash"></i>
                                        </button>
                                    </form>
                                </td>
                            </tr>
                            {% empty %}
                            <tr>
                                <td colspan="4" class="px-5 py-10 text-center text-gray-500">
                                    <i class="fa fa-balance-scale text-4xl text-gray-300 mb-3 block"></i>
                                    <h3 class="text-sm font-bold text-gray-800 mb-1">Aún no hay unidades creadas</h3>
                                    <p class="text-xs">Crea tu primera unidad de medida en el formulario.</p>
                                </td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>

    </div>
</div>
{% endblock %}"""

with open(os.path.join(base_dir, 'gestionar_medidas.html'), 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Plantilla gestionar_medidas.html corregida a estilo CatalinaContable.")
