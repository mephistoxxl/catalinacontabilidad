import os

base_dir = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\templates\inventario\kardex"
os.makedirs(base_dir, exist_ok=True)

ingreso_html = """{% extends "inventario/comun/base.html" %}
{% load static %}

{% block title %}Ingreso de Mercadería{% endblock %}

{% block content %}
<div class="bg-gray-100 min-h-screen pb-10">
    
    <!-- Action Bar Superior -->
    <div class="bg-white border-b border-gray-200 shadow-sm">
        <div class="flex items-center px-4 py-3 space-x-3 overflow-x-auto">
            <h2 class="text-lg font-extrabold text-gray-800 tracking-tight mr-4">Ingreso de Mercadería</h2>
            
            <button type="button" id="btn-guardar" class="flex items-center bg-emerald-600 hover:bg-emerald-700 text-white text-sm font-medium px-4 py-2 rounded-md shadow-sm transition-colors">
                <i class="fa fa-save mr-2"></i> Guardar
            </button>
            <a href="{% url 'inventario:crear_ingreso_mercaderia' %}" class="flex items-center bg-white border border-gray-300 hover:bg-gray-50 text-gray-700 text-sm font-medium px-4 py-2 rounded-md shadow-sm transition-colors no-underline">
                <i class="fa fa-plus mr-2"></i> Nuevo
            </a>
            <a href="{% url 'inventario:visor_kardex' %}" class="flex items-center bg-white border border-gray-300 hover:bg-red-50 text-red-600 text-sm font-medium px-4 py-2 rounded-md shadow-sm transition-colors no-underline">
                <i class="fa fa-times mr-2"></i> Cancelar
            </a>
        </div>
    </div>

    <form method="POST" action="{% url 'inventario:crear_ingreso_mercaderia' %}" id="form-mov">
        {% csrf_token %}
        
        <div class="bg-white border-b border-gray-300 shadow-sm px-4 py-3">
            <div class="grid grid-cols-1 md:grid-cols-6 gap-3 items-end">
                
                <div class="col-span-1">
                    <label class="block text-[10px] font-bold text-gray-600 uppercase mb-0.5">Fecha *</label>
                    <input type="date" name="fecha_emision" required id="fecha_actual" class="w-full text-xs border border-gray-300 p-1.5 focus:border-blue-500 focus:ring-1 focus:ring-blue-500 outline-none rounded-sm">
                </div>
                
                <div class="col-span-2">
                    <label class="block text-[10px] font-bold text-gray-600 uppercase mb-0.5">Bodega Destino *</label>
                    <select name="bodega" required class="w-full text-xs border border-gray-300 p-1.5 focus:border-blue-500 focus:ring-1 focus:ring-blue-500 outline-none rounded-sm bg-gray-50">
                        {% for b in bodegas %}
                        <option value="{{ b.id }}" {% if b.es_principal %}selected{% endif %}>{{ b.nombre }}</option>
                        {% endfor %}
                    </select>
                </div>
                
                <div class="col-span-1">
                    <label class="block text-[10px] font-bold text-gray-600 uppercase mb-0.5">Referencia</label>
                    <input type="text" name="numero_comprobante" placeholder="Opcional" class="w-full text-xs border border-gray-300 p-1.5 focus:border-blue-500 focus:ring-1 focus:ring-blue-500 outline-none rounded-sm">
                </div>
                
                <div class="col-span-2">
                    <label class="block text-[10px] font-bold text-gray-600 uppercase mb-0.5">Concepto / Motivo</label>
                    <input type="text" name="observacion" placeholder="Ingreso por..." required class="w-full text-xs border border-gray-300 p-1.5 focus:border-blue-500 focus:ring-1 focus:ring-blue-500 outline-none rounded-sm">
                </div>

            </div>
        </div>

        <div class="bg-emerald-50 border-b border-emerald-200 px-4 py-2 flex items-center space-x-2">
            <span class="text-xs font-bold text-emerald-800 uppercase w-20">Código:</span>
            <select id="producto_select" class="flex-1 text-xs border border-emerald-300 p-1.5 focus:border-emerald-500 focus:ring-1 focus:ring-emerald-500 outline-none rounded-sm bg-white">
                <option value="">-- Buscar producto --</option>
                {% for p in productos %}
                <option value="{{ p.id }}" data-desc="{{ p.descripcion }}" data-costo="{{ p.costo_actual|default:0 }}">
                    {{ p.codigo }} - {{ p.descripcion }}
                </option>
                {% endfor %}
            </select>
            <button type="button" onclick="agregarFila()" class="bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold px-4 py-1.5 rounded shadow-sm transition-colors">
                <i class="fa fa-plus"></i> Añadir
            </button>
        </div>

        <div class="w-full overflow-x-auto bg-white shadow-sm mt-2">
            <table class="w-full text-left border-collapse" id="tabla-detalles">
                <thead>
                    <tr class="bg-gray-100 border-y border-gray-300 text-[10px] uppercase text-gray-700">
                        <th class="px-2 py-1.5 border-r border-gray-300 font-bold w-10 text-center">Nº</th>
                        <th class="px-2 py-1.5 border-r border-gray-300 font-bold">Producto</th>
                        <th class="px-2 py-1.5 border-r border-gray-300 font-bold w-24 text-right">Cant.</th>
                        <th class="px-2 py-1.5 border-r border-gray-300 font-bold w-20 text-center">Medida</th>
                        <th class="px-2 py-1.5 border-r border-gray-300 font-bold w-28 text-right">Costo Unit.</th>
                        <th class="px-2 py-1.5 border-r border-gray-300 font-bold w-28 text-right">Total</th>
                        <th class="px-2 py-1.5 font-bold w-10 text-center"><i class="fa fa-trash"></i></th>
                    </tr>
                </thead>
                <tbody id="tbody-detalles" class="text-xs">
                </tbody>
            </table>
        </div>

        <div class="bg-white border-t border-gray-300 px-4 py-3 mt-4 flex justify-end">
            <div class="w-64">
                <div class="flex justify-between items-center text-sm font-bold border-b border-gray-200 pb-1 mb-1 text-gray-700">
                    <span>Cantidad Ítems:</span>
                    <span id="total_items">0</span>
                </div>
                <div class="flex justify-between items-center text-lg font-black text-slate-800 pt-1">
                    <span>Total:</span>
                    <span>$<span id="total_general">0.00</span></span>
                </div>
            </div>
        </div>

    </form>
</div>

<script>
    document.addEventListener('DOMContentLoaded', function() {
        document.getElementById('fecha_actual').valueAsDate = new Date();
    });

    let contadorFilas = 1;

    function agregarFila() {
        const select = document.getElementById('producto_select');
        const option = select.options[select.selectedIndex];
        
        if (!option.value) {
            alert("Seleccione un producto.");
            return;
        }

        const id = option.value;
        const desc = option.getAttribute('data-desc');
        const costo = parseFloat(option.getAttribute('data-costo')).toFixed(4);

        const tbody = document.getElementById('tbody-detalles');
        const tr = document.createElement('tr');
        tr.className = "border-b border-gray-200 hover:bg-slate-50 transition-colors";
        
        tr.innerHTML = `
            <td class="px-2 py-1 border-r border-gray-200 text-center text-gray-500 font-mono idx-col">${contadorFilas}</td>
            <td class="px-2 py-1 border-r border-gray-200 font-semibold text-gray-800">
                <input type="hidden" name="productos[]" value="${id}">
                ${desc}
            </td>
            <td class="px-0 py-0 border-r border-gray-200 bg-emerald-50">
                <input type="number" name="cantidades[]" value="1" min="0.01" step="0.01" required onchange="calcularTotales()" onkeyup="calcularTotales()" class="w-full h-full text-right px-2 py-1.5 border-0 bg-transparent outline-none focus:ring-1 focus:ring-emerald-500 font-bold text-emerald-900">
            </td>
            <td class="px-2 py-1 border-r border-gray-200 text-center text-gray-500 text-[10px]">Unidad</td>
            <td class="px-0 py-0 border-r border-gray-200">
                <input type="number" name="costos[]" value="${costo}" min="0" step="0.0001" required onchange="calcularTotales()" onkeyup="calcularTotales()" class="w-full h-full text-right px-2 py-1.5 border-0 bg-transparent outline-none focus:ring-1 focus:ring-emerald-500 text-gray-700">
            </td>
            <td class="px-2 py-1 border-r border-gray-200 text-right font-bold text-gray-900 bg-gray-50 subtotal-fila">
                $${costo}
            </td>
            <td class="px-2 py-1 text-center">
                <button type="button" onclick="eliminarFila(this)" class="text-red-500 hover:text-red-700 text-sm focus:outline-none"><i class="fa fa-times"></i></button>
            </td>
        `;
        
        tbody.appendChild(tr);
        select.value = "";
        contadorFilas++;
        calcularTotales();
    }

    function eliminarFila(btn) {
        btn.closest('tr').remove();
        const filas = document.querySelectorAll('#tbody-detalles tr');
        contadorFilas = 1;
        filas.forEach(f => {
            f.querySelector('.idx-col').textContent = contadorFilas;
            contadorFilas++;
        });
        calcularTotales();
    }

    function calcularTotales() {
        const tbody = document.getElementById('tbody-detalles');
        const filas = tbody.getElementsByTagName('tr');
        let totalGeneral = 0;
        let cantidadItems = 0;

        for (let tr of filas) {
            const cantidad = parseFloat(tr.querySelector('input[name="cantidades[]"]').value) || 0;
            const costo = parseFloat(tr.querySelector('input[name="costos[]"]').value) || 0;
            const subtotal = cantidad * costo;
            
            tr.querySelector('.subtotal-fila').textContent = subtotal.toFixed(4);
            totalGeneral += subtotal;
            cantidadItems += cantidad;
        }

        document.getElementById('total_general').textContent = totalGeneral.toFixed(2);
        document.getElementById('total_items').textContent = cantidadItems.toFixed(2);
    }

    document.getElementById('btn-guardar').addEventListener('click', function() {
        const form = document.getElementById('form-mov');
        
        if (!form.observacion.value) {
            alert("Debe colocar un concepto o motivo.");
            return;
        }

        const tbody = document.getElementById('tbody-detalles');
        if (tbody.getElementsByTagName('tr').length === 0) {
            alert("Agregue al menos un producto.");
            return;
        }
        
        if (!form.checkValidity()) {
            form.reportValidity();
            return;
        }

        if(confirm('¿Confirmar ingreso de mercadería?')) {
            form.submit();
        }
    });
</script>
{% endblock %}"""

salida_html = ingreso_html.replace('Ingreso de Mercadería', 'Salida de Mercadería')
salida_html = salida_html.replace('crear_ingreso_mercaderia', 'crear_salida_mercaderia')
salida_html = salida_html.replace('bg-emerald-', 'bg-orange-')
salida_html = salida_html.replace('text-emerald-', 'text-orange-')
salida_html = salida_html.replace('hover:bg-emerald-', 'hover:bg-orange-')
salida_html = salida_html.replace('ring-emerald-', 'ring-orange-')
salida_html = salida_html.replace('Bodega Destino', 'Bodega Origen')
salida_html = salida_html.replace('Ingreso por...', 'Salida por...')
salida_html = salida_html.replace('¿Confirmar ingreso de mercadería?', '¿Confirmar salida de mercadería?')

with open(os.path.join(base_dir, 'ingreso_mercaderia.html'), 'w', encoding='utf-8') as f:
    f.write(ingreso_html)

with open(os.path.join(base_dir, 'salida_mercaderia.html'), 'w', encoding='utf-8') as f:
    f.write(salida_html)

print("Plantillas creadas exitosamente.")
