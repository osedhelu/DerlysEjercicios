"""
Archivo de prueba simple para el sistema de alquiler de vehículos.
"""

from datetime import datetime, timedelta
from Cliente import Cliente
from Vehiculo import Vehiculo

from Sucursal import Sucursal


def main():
    """Prueba básica del sistema"""

    print("\n" + "=" * 60)
    print("SISTEMA DE ALQUILER DE VEHÍCULOS - PRUEBA")
    print("=" * 60 + "\n")

    # 1. CREAR SUCURSAL
    print("1. CREANDO SUCURSAL")
    sucursal = Sucursal("RentaCar Centro", "Av. Principal #123")
    print(sucursal)
    print()

    # 2. CREAR VEHÍCULOS
    print("2. AGREGANDO VEHÍCULOS")
    vehiculo1 = Vehiculo("ABC-123", "Toyota", "Corolla")
    vehiculo2 = Vehiculo("DEF-456", "Honda", "Civic")
    sucursal.agregar_vehiculo(vehiculo1)
    sucursal.agregar_vehiculo(vehiculo2)
    print()

    # 3. CREAR CLIENTES
    print("3. REGISTRANDO CLIENTES")
    licencia = datetime.now() + timedelta(days=365)
    cliente1 = Cliente("12345678", "Juan Pérez", licencia)
    cliente2 = Cliente("87654321", "María García", licencia)
    print(cliente1)
    print(cliente2)
    print()

    # 4. PRUEBA DE GETTERS
    print("4. PROBANDO GETTERS")
    print(f"   Cliente DNI: {cliente1.dni}")
    print(f"   Cliente Nombre: {cliente1.nombre}")
    print(f"   Vehículo Placa: {vehiculo1.placa}")
    print(f"   Vehículo Marca: {vehiculo1.marca}")
    print(f"   Vehículo Disponible: {vehiculo1.disponible}")
    print()

    # 5. PRUEBA DE SETTERS
    print("5. PROBANDO SETTERS")
    print(f"   Nombre antes: {cliente2.nombre}")
    cliente2.nombre = "María García López"
    print(f"   Nombre después: {cliente2.nombre}")
    print()

    # 6. CREAR ALQUILER
    print("6. CREANDO ALQUILER")
    alquiler1 = sucursal.crear_alquiler(cliente1, vehiculo1, 50.0, 5)

    # 7. GETTERS DEL ALQUILER
    print("7. INFORMACIÓN DEL ALQUILER")
    print(f"   ID: {alquiler1.id_transaccion}")
    print(f"   Cliente: {alquiler1.cliente.nombre}")
    print(f"   Vehículo: {alquiler1.vehiculo.placa}")
    print(f"   Costo por día: ${alquiler1.costo_dia}")
    print(f"   Días: {alquiler1.dias}")
    print(f"   Costo total: ${alquiler1.costo_total}")
    print(f"   Activo: {alquiler1.activo}")
    print()

    # 8. MODIFICAR CON SETTER
    print("8. MODIFICANDO ALQUILER CON SETTER")
    print(f"   Días antes: {alquiler1.dias}")
    print(f"   Total antes: ${alquiler1.costo_total}")
    alquiler1.dias = 7
    print(f"   Días después: {alquiler1.dias}")
    print(f"   Total después: ${alquiler1.costo_total}")
    print()

    # 9. RENOVAR LICENCIA
    print("9. PROBANDO renovar_licencia()")
    nueva_fecha = datetime.now() + timedelta(days=730)
    cliente1.renovar_licencia(nueva_fecha)
    print()

    # 10. FINALIZAR ALQUILER
    print("10. PROBANDO finalizar_alquiler()")
    alquiler1.finalizar_alquiler(1500)

    # 11. CREAR SEGUNDO ALQUILER Y DEVOLVER
    print("11. PROBANDO registrar_devolucion()")
    alquiler2 = sucursal.crear_alquiler(cliente2, vehiculo2, 60.0, 3)
    sucursal.registrar_devolucion(vehiculo2)

    # 12. ACTUALIZAR DISPONIBILIDAD
    print("12. PROBANDO actualizar_disponibilidad()")
    vehiculo2.actualizar_disponibilidad(False)
    print()

    print("\n" + "=" * 60)
    print(" PRUEBA COMPLETADA")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
