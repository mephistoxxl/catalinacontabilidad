import os
import sys
import django
from decimal import Decimal

# Configurar el entorno de Django
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sistema.settings')
django.setup()

from inventario.models import Empresa, Producto, Bodega, ProductoBodega, MovimientoInventario, DetalleMovimiento
from django.utils import timezone
from django.db import transaction

def migrar_stock():
    empresas = Empresa.objects.all()
    for empresa in empresas:
        print(f"Procesando empresa: {empresa.razon_social}")
        
        with transaction.atomic():
            # Intentar obtener la dirección desde las opciones
            opciones = empresa.opciones.first()
            direccion = opciones.direccion_establecimiento if opciones else ''
            
            # Crear bodega principal si no existe
            bodega, created = Bodega._unsafe_objects.get_or_create(
                empresa=empresa,
                es_principal=True,
                defaults={
                    'nombre': 'Bodega Principal',
                    'direccion': direccion,
                    'activa': True
                }
            )
            
            if created:
                print(f"  - Bodega Principal creada.")
            else:
                print(f"  - Bodega Principal ya existía.")

            productos = Producto._unsafe_objects.filter(empresa=empresa)
            movimiento = None
            detalles_a_crear = []
            
            for producto in productos:
                # Solo migramos si tiene disponibilidad asignada (incluso 0)
                if producto.disponible is not None:
                    prod_bodega, pb_created = ProductoBodega._unsafe_objects.get_or_create(
                        empresa=empresa,
                        producto=producto,
                        bodega=bodega,
                        defaults={'stock_actual': producto.disponible}
                    )
                    
                    if pb_created and producto.disponible > 0:
                        # Crear cabecera de movimiento inicial si no existe
                        if not movimiento:
                            movimiento = MovimientoInventario(
                                empresa=empresa,
                                fecha=timezone.now(),
                                tipo='INGRESO',
                                motivo='INICIAL',
                                bodega_destino=bodega,
                                observacion='Migración inicial de stock global a Bodega Principal'
                            )
                            movimiento.save()
                        
                        detalles_a_crear.append(DetalleMovimiento(
                            empresa=empresa,
                            movimiento=movimiento,
                            producto=producto,
                            cantidad=producto.disponible,
                            costo_unitario=producto.costo_actual or Decimal('0.00'),
                            saldo_posterior=producto.disponible
                        ))
            
            if detalles_a_crear:
                DetalleMovimiento._unsafe_objects.bulk_create(detalles_a_crear)
                print(f"  - Creados {len(detalles_a_crear)} registros de Kárdex inicial.")

if __name__ == '__main__':
    migrar_stock()
    print("Migración completada exitosamente.")
