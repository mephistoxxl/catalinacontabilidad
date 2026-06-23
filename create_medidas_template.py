import os

base_dir = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\templates\inventario\compras"
os.makedirs(base_dir, exist_ok=True)

html_content = """{% extends "inventario/comun/base.html" %}
{% load static %}

{% block title %}Gestión de Medidas{% endblock %}

{% block content %}
<div class="bg-gray-100 min-h-screen pb-10">
    
    <!-- Action Bar Superior -->
    <div class="bg-white border-b border-gray-200 shadow-sm mb-4">
        <div class="flex items-center px-6 py-4 justify-between">
            <div class="flex items-center space-x-3">
                <i class="fa fa-balance-scale text-indigo-600 text-xl"></i>
                <h2 class="text-xl font-extrabold text-gray-800 tracking-tight">Gestor de Medidas</h2>
            </div>
        </div>
    </div>

    <!-- Contenido Principal -->
    <div class="px-6 flex flex-col md:flex-row gap-6">
        
        <!-- Formulario de Creación -->
        <div class="w-full md:w-1/3">
            <div class="bg-white rounded-lg shadow-sm border border-gray-200 p-5">
                <h3 class="text-sm font-bold text-gray-700 uppercase tracking-wider mb-4 border-b pb-2">Nueva Medida</h3>
                
                <form method="POST" action="{% url 'inventario:gestionar_medidas' %}">
                    {% csrf_token %}
                    <input type="hidden" name="accion" value="crear">
                    
                    <div class="mb-4">
                        <label class="block text-xs font-bold text-gray-600 mb-1">Descripción</label>
                        <input type="text" name="descripcion" placeholder="Ej. QUINTAL" required
                            class="w-full border border-gray-300 p-2 text-sm focus:border-indigo-500 rounded-sm outline-none uppercase transition-colors">
                    </div>
                    
                    <div class="mb-5">
                        <label class="block text-xs font-bold text-gray-600 mb-1">Descripción Corta</label>
                        <input type="text" name="descripcion_corta" placeholder="Ej. QQ" required
                            class="w-full border border-gray-300 p-2 text-sm focus:border-indigo-500 rounded-sm outline-none uppercase transition-colors">
                    </div>
                    
                    <button type="submit" class="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-2 px-4 rounded-sm transition-colors text-sm flex items-center justify-center">
                        <i class="fa fa-save mr-2"></i> Guardar Medida
                    </button>
                </form>
            </div>
        </div>

        <!-- Tabla de Medidas -->
        <div class="w-full md:w-2/3">
            <div class="bg-white rounded-lg shadow-sm border border-gray-200 overflow-hidden">
                <div class="bg-gray-50 px-5 py-3 border-b border-gray-200">
                    <h3 class="text-sm font-bold text-gray-700 uppercase tracking-wider">Medidas Existentes</h3>
                </div>
                
                <div class="overflow-x-auto">
                    <table class="w-full text-left border-collapse">
                        <thead>
                            <tr class="bg-gray-100 border-b border-gray-200 text-xs uppercase text-gray-600">
                                <th class="px-5 py-3 font-bold w-16 text-center">ID</th>
                                <th class="px-5 py-3 font-bold">Descripción</th>
                                <th class="px-5 py-3 font-bold">Desc. Corta</th>
                                <th class="px-5 py-3 font-bold text-center w-20">Acciones</th>
                            </tr>
                        </thead>
                        <tbody class="text-sm divide-y divide-gray-100">
                            {% for m in medidas %}
                            <tr class="hover:bg-amber-50 transition-colors">
                                <td class="px-5 py-3 text-center text-gray-500 font-mono">{{ m.id }}</td>
                                <td class="px-5 py-3 font-semibold text-gray-800">{{ m.descripcion }}</td>
                                <td class="px-5 py-3 text-gray-600">{{ m.descripcion_corta }}</td>
                                <td class="px-5 py-3 text-center">
                                    <form method="POST" action="{% url 'inventario:gestionar_medidas' %}" onsubmit="return confirm('¿Estás seguro de eliminar esta medida?');">
                                        {% csrf_token %}
                                        <input type="hidden" name="accion" value="eliminar">
                                        <input type="hidden" name="medida_id" value="{{ m.id }}">
                                        <button type="submit" class="text-red-500 hover:text-red-700 bg-red-50 hover:bg-red-100 p-2 rounded transition-colors" title="Eliminar">
                                            <i class="fa fa-trash"></i>
                                        </button>
                                    </form>
                                </td>
                            </tr>
                            {% empty %}
                            <tr>
                                <td colspan="4" class="px-5 py-10 text-center text-gray-500">
                                    <i class="fa fa-inbox text-4xl text-gray-300 mb-3 block"></i>
                                    No hay unidades de medida registradas.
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

print("Plantilla gestionar_medidas.html creada exitosamente.")
