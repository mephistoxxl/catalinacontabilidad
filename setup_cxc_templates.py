import os

# Create tesoreria folder
tesoreria_dir = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\templates\inventario\tesoreria"
os.makedirs(tesoreria_dir, exist_ok=True)

# 1. cxc_listar.html
cxc_listar = """{% extends "inventario/comun/base.html" %}
{% block title %}Cuentas por Cobrar{% endblock %}

{% block content %}
<div class="p-4 md:p-6 max-w-7xl mx-auto">
    <div class="flex justify-between items-center mb-6">
        <div>
            <h1 class="text-2xl font-bold text-gray-800 tracking-tight">Cuentas por Cobrar (CxC)</h1>
            <p class="text-sm text-gray-500 mt-1">Gestión de cartera y saldos pendientes por cliente.</p>
        </div>
    </div>

    <div class="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden">
        <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse">
                <thead>
                    <tr class="bg-gray-50 border-b border-gray-200 text-xs font-semibold text-gray-600 uppercase tracking-wider">
                        <th class="px-6 py-4">Cliente</th>
                        <th class="px-6 py-4">Identificación</th>
                        <th class="px-6 py-4 text-right">Deuda Total Vencida</th>
                        <th class="px-6 py-4 text-center">Acciones</th>
                    </tr>
                </thead>
                <tbody class="text-sm divide-y divide-gray-100">
                    {% for c in clientes %}
                    <tr class="hover:bg-gray-50 transition-colors">
                        <td class="px-6 py-4 font-medium text-gray-800">
                            {{ c.cliente__nombre_comercial|default:c.cliente__razon_social }}
                        </td>
                        <td class="px-6 py-4 text-gray-500">{{ c.cliente__identificacion }}</td>
                        <td class="px-6 py-4 text-right font-bold text-red-600">
                            ${{ c.total_deuda }}
                        </td>
                        <td class="px-6 py-4 text-center">
                            <a href="{% url 'inventario:detalle_cxc' cliente_id=c.cliente__id %}" class="inline-flex items-center px-3 py-1.5 bg-gray-100 text-gray-700 hover:bg-gray-200 rounded-md transition-colors text-xs font-semibold">
                                <i class="fa fa-eye mr-2"></i> Ver Facturas
                            </a>
                        </td>
                    </tr>
                    {% empty %}
                    <tr>
                        <td colspan="4" class="px-6 py-12 text-center text-gray-500">
                            <i class="fa fa-smile-o text-5xl text-gray-300 mb-4 block"></i>
                            <h3 class="text-lg font-bold text-gray-800 mb-1">¡Excelente noticia!</h3>
                            <p>No tienes cuentas por cobrar pendientes. Tus clientes están al día.</p>
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}"""

with open(os.path.join(tesoreria_dir, "cxc_listar.html"), "w", encoding="utf-8") as f:
    f.write(cxc_listar)

# 2. cxc_detalle.html
cxc_detalle = """{% extends "inventario/comun/base.html" %}
{% block title %}Detalle de CxC - {{ cliente.nombre_comercial|default:cliente.razon_social }}{% endblock %}

{% block content %}
<div class="p-4 md:p-6 max-w-5xl mx-auto">
    <!-- Botón Volver -->
    <a href="{% url 'inventario:listar_cxc' %}" class="inline-flex items-center text-sm font-medium text-gray-500 hover:text-gray-900 mb-6 transition-colors">
        <i class="fa fa-arrow-left mr-2"></i> Volver a Cartera
    </a>

    <!-- Tarjeta de Resumen -->
    <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6 mb-6 flex justify-between items-center">
        <div>
            <h1 class="text-xl font-bold text-gray-800">{{ cliente.nombre_comercial|default:cliente.razon_social }}</h1>
            <p class="text-sm text-gray-500 mt-1"><i class="fa fa-id-card-o mr-1"></i> {{ cliente.identificacion }}</p>
        </div>
        <div class="text-right">
            <p class="text-xs text-gray-500 uppercase font-semibold mb-1">Total Adeudado</p>
            <p class="text-3xl font-bold text-red-600">${{ total_adeudado }}</p>
        </div>
    </div>

    <!-- Lista de Facturas Pendientes -->
    <h3 class="text-lg font-bold text-gray-800 mb-4">Facturas Pendientes</h3>
    
    <div class="space-y-4">
        {% for c in cuentas %}
        <div class="bg-white border border-gray-200 rounded-lg shadow-sm p-5 flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
            <div class="flex-1">
                <div class="flex items-center gap-3 mb-2">
                    <span class="bg-red-100 text-red-800 text-xs font-bold px-2.5 py-0.5 rounded uppercase tracking-wider">
                        {{ c.estado }}
                    </span>
                    <h4 class="text-md font-bold text-gray-900">Factura {{ c.factura.secuencia }}</h4>
                </div>
                <div class="text-sm text-gray-500 grid grid-cols-2 md:flex gap-x-6 gap-y-2">
                    <p><i class="fa fa-calendar mr-1"></i> Emisión: <span class="font-medium text-gray-700">{{ c.fecha_emision|date:"d M Y" }}</span></p>
                    <p><i class="fa fa-calendar-times-o mr-1"></i> Vence: <span class="font-medium text-gray-700">{{ c.fecha_vencimiento|date:"d M Y"|default:"N/A" }}</span></p>
                </div>
            </div>
            
            <div class="text-right flex-shrink-0">
                <p class="text-xs text-gray-500 mb-1">Total: ${{ c.monto_total }}</p>
                <p class="text-xl font-bold text-gray-800">Saldo: <span class="text-red-600">${{ c.saldo_pendiente }}</span></p>
                <button onclick="abrirModalAbono('{{ c.id }}', '{{ c.factura.secuencia }}', '{{ c.saldo_pendiente }}')" class="mt-3 w-full inline-flex justify-center items-center px-4 py-2 bg-green-600 hover:bg-green-700 text-white text-sm font-medium rounded-lg shadow-sm transition-colors">
                    <i class="fa fa-money mr-2"></i> Registrar Abono
                </button>
            </div>
        </div>
        {% empty %}
        <div class="bg-white border border-gray-200 rounded-lg shadow-sm p-8 text-center">
            <i class="fa fa-check-circle text-4xl text-green-500 mb-3 block"></i>
            <h3 class="text-md font-bold text-gray-800">No hay facturas pendientes</h3>
            <p class="text-sm text-gray-500">Este cliente está al día.</p>
        </div>
        {% endfor %}
    </div>
</div>

<!-- Modal para Registrar Abono -->
<div id="modalAbono" class="fixed inset-0 z-50 hidden bg-gray-900 bg-opacity-50 overflow-y-auto h-full w-full backdrop-blur-sm">
    <div class="relative top-20 mx-auto p-5 border w-96 shadow-xl rounded-xl bg-white">
        <div class="mt-2 text-left">
            <h3 class="text-lg font-bold text-gray-900 mb-4" id="modalTitle">Registrar Abono</h3>
            <form method="POST" action="{% url 'inventario:registrar_abono_cxc' %}">
                {% csrf_token %}
                <input type="hidden" name="cxc_id" id="input_cxc_id">
                
                <div class="space-y-4">
                    <div>
                        <label class="block text-xs font-semibold text-gray-700 mb-1">Monto a Abonar ($)</label>
                        <input type="number" step="0.01" min="0.01" name="monto" id="input_monto" required class="w-full border-gray-300 rounded-md shadow-sm focus:border-green-500 focus:ring-green-500 text-sm p-2 border">
                        <p class="text-xs text-gray-500 mt-1">Saldo máximo: $<span id="lbl_saldo_maximo"></span></p>
                    </div>
                    
                    <div>
                        <label class="block text-xs font-semibold text-gray-700 mb-1">Método de Pago</label>
                        <select name="metodo_pago" class="w-full border-gray-300 rounded-md shadow-sm focus:border-green-500 focus:ring-green-500 text-sm p-2 border">
                            <option value="EFECTIVO">Efectivo</option>
                            <option value="TRANSFERENCIA">Transferencia / Depósito</option>
                            <option value="CHEQUE">Cheque</option>
                            <option value="TARJETA">Tarjeta de Crédito/Débito</option>
                        </select>
                    </div>
                    
                    <div>
                        <label class="block text-xs font-semibold text-gray-700 mb-1">Referencia (Opcional)</label>
                        <input type="text" name="referencia" placeholder="Ej. Cheque #1234, Transferencia" class="w-full border-gray-300 rounded-md shadow-sm focus:border-green-500 focus:ring-green-500 text-sm p-2 border">
                    </div>
                </div>
                
                <div class="items-center px-4 py-3 mt-4 flex gap-3 justify-end bg-gray-50 -mx-5 -mb-5 rounded-b-xl border-t border-gray-200">
                    <button type="button" onclick="cerrarModalAbono()" class="px-4 py-2 bg-white text-gray-700 text-sm font-medium rounded-lg border border-gray-300 hover:bg-gray-50">
                        Cancelar
                    </button>
                    <button type="submit" class="px-4 py-2 bg-green-600 text-white text-sm font-medium rounded-lg hover:bg-green-700 shadow-sm">
                        Confirmar Pago
                    </button>
                </div>
            </form>
        </div>
    </div>
</div>

<script>
    function abrirModalAbono(cxc_id, factura_sec, saldo) {
        document.getElementById('modalAbono').classList.remove('hidden');
        document.getElementById('modalTitle').innerText = 'Abonar a Factura ' + factura_sec;
        document.getElementById('input_cxc_id').value = cxc_id;
        document.getElementById('input_monto').value = saldo;
        document.getElementById('input_monto').max = saldo;
        document.getElementById('lbl_saldo_maximo').innerText = saldo;
    }
    function cerrarModalAbono() {
        document.getElementById('modalAbono').classList.add('hidden');
    }
</script>
{% endblock %}"""

with open(os.path.join(tesoreria_dir, "cxc_detalle.html"), "w", encoding="utf-8") as f:
    f.write(cxc_detalle)

# 3. Update urls.py
urls_path = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\urls.py"
with open(urls_path, "r", encoding="utf-8") as f:
    urls_content = f.read()

urls_to_add = """
    # Tesorería: Cuentas por Cobrar
    path('tesoreria/cxc/', views.ListarCxCView.as_view(), name='listar_cxc'),
    path('tesoreria/cxc/cliente/<int:cliente_id>/', views.DetalleCxCView.as_view(), name='detalle_cxc'),
    path('tesoreria/cxc/abonar/', views.RegistrarAbonoCxCView.as_view(), name='registrar_abono_cxc'),
"""

if "listar_cxc" not in urls_content:
    urls_content = urls_content.replace(
        "    path('compras/lineas/eliminar/<int:id>/', views.eliminar_linea, name='eliminar_linea'),",
        "    path('compras/lineas/eliminar/<int:id>/', views.eliminar_linea, name='eliminar_linea'),\n" + urls_to_add
    )
    with open(urls_path, "w", encoding="utf-8") as f:
        f.write(urls_content)

# 4. Update sidebar.html
sidebar_path = r"C:\Users\CORE I7\Desktop\catalinacontable\inventario\templates\inventario\comun\sidebar.html"
with open(sidebar_path, "r", encoding="utf-8") as f:
    sidebar_content = f.read()

sidebar_to_add = """
                        <!-- Tesorería -->
                        <li class="w-full">
                            <button class="dropdown-btn flex items-center justify-between w-full px-6 py-4 text-sm hover:bg-gray-100 transition-colors text-black font-medium bg-white">
                                <div class="flex items-center">
                                    <i class="fa fa-money mr-3 w-4 text-gray-600"></i>
                                    Tesorería
                                </div>
                                <i class="fa fa-chevron-down text-xs transform transition-transform text-gray-600"></i>
                            </button>
                            <ul class="dropdown-menu hidden pl-0 mt-1 space-y-1">
                                <li class="w-full">
                                    <a href="{% url 'inventario:listar_cxc' %}" class="flex items-center w-full px-4 py-3 text-sm hover:bg-gray-100 transition-colors no-underline text-black bg-white">
                                        <i class="fa fa-handshake-o mr-3 w-4 text-gray-600"></i>
                                        Cuentas por Cobrar (CxC)
                                    </a>
                                </li>
                            </ul>
                        </li>"""

if "listar_cxc" not in sidebar_content:
    sidebar_content = sidebar_content.replace(
        "                        <!-- Liquidaciones de compra -->",
        sidebar_to_add + "\n\n                        <!-- Liquidaciones de compra -->"
    )
    with open(sidebar_path, "w", encoding="utf-8") as f:
        f.write(sidebar_content)

print("Templates, URLs y Sidebar configurados.")
