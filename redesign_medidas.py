import os

base_dir = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\templates\inventario\compras"
html_content = """{% extends "inventario/comun/base.html" %}
{% load static %}

{% block title %}Gestión de Medidas{% endblock %}

{% block content %}
<div class="bg-[#ecf0f1] min-h-screen p-4 font-sans text-gray-800" style="font-family: Arial, Helvetica, sans-serif;">
    
    <!-- Action Bar Superior -->
    <div class="flex space-x-1 border-b border-gray-300 pb-2 mb-3">
        <button type="button" onclick="document.getElementById('form-medida').submit();" class="bg-[#f39c12] hover:bg-[#e67e22] text-white text-[11px] font-bold py-1.5 px-3 rounded-sm shadow flex items-center border border-[#d68910]">
            Nuevo <i class="fa fa-plus ml-2"></i>
        </button>
        <button type="button" class="bg-[#f39c12] hover:bg-[#e67e22] text-white text-[11px] font-bold py-1.5 px-3 rounded-sm shadow flex items-center border border-[#d68910]">
            Modificar <i class="fa fa-pencil ml-2"></i>
        </button>
        <button type="button" class="bg-[#e74c3c] hover:bg-[#c0392b] text-white text-[11px] font-bold py-1.5 px-3 rounded-sm shadow flex items-center border border-[#c0392b]">
            Eliminar <i class="fa fa-trash ml-2"></i>
        </button>
        <button type="button" class="bg-[#bdc3c7] text-gray-100 text-[11px] font-bold py-1.5 px-3 rounded-sm shadow flex items-center border border-[#95a5a6] cursor-not-allowed">
            Guardar <i class="fa fa-save ml-2 text-gray-400"></i>
        </button>
        <button type="button" class="bg-[#bdc3c7] text-gray-100 text-[11px] font-bold py-1.5 px-3 rounded-sm shadow flex items-center border border-[#95a5a6] cursor-not-allowed">
            Cancelar <i class="fa fa-times ml-2 text-gray-400"></i>
        </button>
    </div>

    <!-- Tabs -->
    <div class="flex border-b border-gray-300 mb-4">
        <div class="bg-[#d5d8dc] text-gray-600 text-[11px] font-bold px-4 py-1.5 rounded-t border-t border-l border-r border-gray-300 shadow-sm relative top-[1px]">
            Datos Generales
        </div>
    </div>

    <!-- Formulario / Vista de Datos -->
    <form id="form-medida" method="POST" action="{% url 'inventario:gestionar_medidas' %}" class="mb-6 pl-2">
        {% csrf_token %}
        <input type="hidden" name="accion" value="crear">
        
        <div class="flex items-center space-x-12 mb-2">
            <div class="flex items-center">
                <label class="text-[11px] text-gray-700 w-24">ID Medida:</label>
                <input type="text" disabled value="NUEVO" class="bg-[#e5e7e9] border border-gray-300 text-[11px] px-2 py-1 w-32 shadow-inner text-gray-500 outline-none">
            </div>
            <div class="flex items-center">
                <label class="text-[11px] text-gray-700 w-28 text-right pr-2">Descripción Corta:</label>
                <input type="text" name="descripcion_corta" required class="border border-gray-300 text-[11px] px-2 py-1 w-40 shadow-inner outline-none focus:border-[#f39c12]">
            </div>
        </div>
        
        <div class="flex items-center mb-4">
            <label class="text-[11px] text-gray-700 w-24">Descripción:</label>
            <input type="text" name="descripcion" required class="border border-gray-300 text-[11px] px-2 py-1 w-96 shadow-inner outline-none focus:border-[#f39c12]">
        </div>
        
        <!-- Botón guardado oculto para disparar por JS, o se puede usar el Nuevo de arriba -->
        <button type="submit" class="hidden">Guardar</button>
    </form>

    <!-- Tabla -->
    <div class="bg-white border border-gray-300 shadow-sm max-w-4xl">
        <table class="w-full text-left border-collapse text-[11px]">
            <thead>
                <tr class="bg-[#fdfefe] border-b border-gray-300">
                    <th class="px-2 py-2 font-bold text-gray-700 border-r border-gray-200 w-12">ID <i class="fa fa-search text-gray-400 font-normal float-right mt-0.5"></i></th>
                    <th class="px-2 py-2 font-bold text-gray-700 border-r border-gray-200 text-center">Descripción</th>
                    <th class="px-2 py-2 font-bold text-gray-700 w-40 text-center border-r border-gray-200">Descripción Corta <i class="fa fa-filter text-gray-400 font-normal float-right mt-0.5"></i></th>
                    <th class="w-8"></th>
                </tr>
            </thead>
            <tbody class="divide-y divide-gray-200">
                {% for m in medidas %}
                <tr class="hover:bg-[#fdebd0] cursor-pointer {% if forloop.last %}bg-[#f8c471] text-gray-900 font-semibold{% else %}text-gray-700{% endif %}">
                    <td class="px-2 py-1 border-r border-gray-200 text-center">{{ m.id }}</td>
                    <td class="px-2 py-1 border-r border-gray-200">{{ m.descripcion }}</td>
                    <td class="px-2 py-1 border-r border-gray-200 text-center">{{ m.descripcion_corta }}</td>
                    <td class="text-center">
                        <form method="POST" action="{% url 'inventario:gestionar_medidas' %}" onsubmit="return confirm('¿Eliminar?');" class="inline">
                            {% csrf_token %}
                            <input type="hidden" name="accion" value="eliminar">
                            <input type="hidden" name="medida_id" value="{{ m.id }}">
                            <button type="submit" class="text-red-500 hover:text-red-700 p-0.5">
                                <i class="fa fa-trash"></i>
                            </button>
                        </form>
                    </td>
                </tr>
                {% empty %}
                <tr>
                    <td colspan="4" class="px-2 py-4 text-center text-gray-500">No hay unidades registradas.</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>

</div>
{% endblock %}"""

with open(os.path.join(base_dir, 'gestionar_medidas.html'), 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Template rediseñado a ERP clásico")
