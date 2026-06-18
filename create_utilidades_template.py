import os

base_dir = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\templates\inventario\reportes"
os.makedirs(base_dir, exist_ok=True)

html_content = """{% extends "inventario/comun/base.html" %}
{% load static %}

{% block title %}Reporte de Utilidades y Ganancias{% endblock %}

{% block content %}
<div class="bg-gray-100 min-h-screen pb-10">
    
    <!-- Action Bar Superior -->
    <div class="bg-white border-b border-gray-200 shadow-sm">
        <div class="flex items-center px-4 py-3 justify-between">
            <div class="flex items-center space-x-3">
                <h2 class="text-lg font-extrabold text-gray-800 tracking-tight mr-4">Reporte de Utilidades</h2>
                <span class="text-xs text-gray-500 hidden md:block border-l border-gray-300 pl-3">Rentabilidad bruta de productos vendidos.</span>
            </div>
            
            <form method="GET" class="flex items-center space-x-2">
                <input type="date" name="desde" value="{{ desde }}" class="text-xs border border-gray-300 p-1.5 focus:border-indigo-500 rounded-sm outline-none">
                <span class="text-xs text-gray-500">hasta</span>
                <input type="date" name="hasta" value="{{ hasta }}" class="text-xs border border-gray-300 p-1.5 focus:border-indigo-500 rounded-sm outline-none">
                <button type="submit" class="bg-indigo-600 hover:bg-indigo-700 text-white px-3 py-1.5 rounded-sm text-xs font-bold transition-colors">
                    <i class="fa fa-filter"></i> Filtrar
                </button>
            </form>
        </div>
    </div>

    <!-- Dashboard Resumen -->
    <div class="grid grid-cols-1 md:grid-cols-3 gap-4 p-4">
        <div class="bg-white rounded-lg shadow-sm p-4 border border-gray-100 border-l-4 border-l-blue-500">
            <h3 class="text-xs font-bold text-gray-500 uppercase tracking-wider mb-1">Total Ingresos (Ventas)</h3>
            <p class="text-2xl font-black text-gray-800">${{ total_ventas|floatformat:2 }}</p>
        </div>
        <div class="bg-white rounded-lg shadow-sm p-4 border border-gray-100 border-l-4 border-l-red-500">
            <h3 class="text-xs font-bold text-gray-500 uppercase tracking-wider mb-1">Costo de Mercadería</h3>
            <p class="text-2xl font-black text-gray-800">${{ total_costos|floatformat:2 }}</p>
        </div>
        <div class="bg-white rounded-lg shadow-sm p-4 border border-gray-100 border-l-4 border-l-emerald-500">
            <h3 class="text-xs font-bold text-gray-500 uppercase tracking-wider mb-1">Ganancia Bruta ({{ margen_global|floatformat:1 }}%)</h3>
            <p class="text-3xl font-black text-emerald-600">${{ total_ganancia|floatformat:2 }}</p>
        </div>
    </div>

    <!-- Tabla Detalle -->
    <div class="px-4">
        <div class="w-full overflow-x-auto bg-white shadow-sm rounded-lg border border-gray-200">
            <table class="w-full text-left border-collapse">
                <thead>
                    <tr class="bg-gray-50 border-b border-gray-200 text-[10px] uppercase text-gray-600">
                        <th class="px-4 py-3 font-bold w-24">Código</th>
                        <th class="px-4 py-3 font-bold">Producto</th>
                        <th class="px-4 py-3 font-bold text-right w-24">Vendidos</th>
                        <th class="px-4 py-3 font-bold text-right w-32">Ventas ($)</th>
                        <th class="px-4 py-3 font-bold text-right w-32">Costo ($)</th>
                        <th class="px-4 py-3 font-bold text-right w-32 text-emerald-700">Ganancia ($)</th>
                        <th class="px-4 py-3 font-bold text-right w-24">Margen</th>
                    </tr>
                </thead>
                <tbody class="text-xs divide-y divide-gray-100">
                    {% for r in resultados %}
                    <tr class="hover:bg-slate-50 transition-colors">
                        <td class="px-4 py-3 font-mono text-gray-500">{{ r.codigo }}</td>
                        <td class="px-4 py-3 font-semibold text-gray-800">{{ r.descripcion }}</td>
                        <td class="px-4 py-3 text-right font-bold text-gray-700">{{ r.cantidad|floatformat:2 }}</td>
                        <td class="px-4 py-3 text-right text-gray-600">${{ r.ventas|floatformat:2 }}</td>
                        <td class="px-4 py-3 text-right text-gray-600">${{ r.costos|floatformat:2 }}</td>
                        <td class="px-4 py-3 text-right font-black text-emerald-600">${{ r.ganancia|floatformat:2 }}</td>
                        <td class="px-4 py-3 text-right font-bold {% if r.margen < 20 %}text-red-500{% elif r.margen < 40 %}text-yellow-600{% else %}text-emerald-500{% endif %}">
                            {{ r.margen|floatformat:1 }}%
                        </td>
                    </tr>
                    {% empty %}
                    <tr>
                        <td colspan="7" class="px-4 py-10 text-center text-gray-500">
                            <i class="fa fa-info-circle text-3xl text-gray-300 mb-2 block"></i>
                            No hay ventas registradas en este periodo.
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>

</div>
{% endblock %}"""

with open(os.path.join(base_dir, 'utilidades.html'), 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Plantilla de utilidades creada.")
