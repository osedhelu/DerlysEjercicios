"""Prueba del sistema de reservas de hotel."""

from Huesped import Huesped
from Habitacion import Habitacion
from Hotel import Hotel


def main():
    print("\n" + "="*50)
    print("SISTEMA DE RESERVAS DE HOTEL - PRUEBA")
    print("="*50 + "\n")
    
    # 1. CREAR HOTEL
    print("1. CREANDO HOTEL")
    hotel = Hotel("Hotel Paradise")
    print(hotel)
    print()
    
    # 2. CREAR HABITACIONES
    print("2. AGREGANDO HABITACIONES")
    hab1 = Habitacion(101, 100.0)
    hab2 = Habitacion(102, 150.0)
    hab3 = Habitacion(201, 200.0)
    hotel.agregar_habitacion(hab1)
    hotel.agregar_habitacion(hab2)
    hotel.agregar_habitacion(hab3)
    print()
    
    # 3. CREAR HUÉSPEDES
    print("3. REGISTRANDO HUÉSPEDES")
    huesped1 = Huesped("Laura Martínez", "555-1234")
    huesped2 = Huesped("Pedro Gómez", "555-5678")
    print(huesped1)
    print(huesped2)
    print()
    
    # 4. GETTERS DE HUÉSPED
    print("4. PROBANDO GETTERS DE HUÉSPED")
    print(f"   Nombre: {huesped1.nombre}")
    print(f"   Teléfono: {huesped1.telefono}")
    print()
    
    # 5. SETTERS DE HUÉSPED
    print("5. PROBANDO SETTERS DE HUÉSPED")
    print(f"   Teléfono antes: {huesped2.telefono}")
    huesped2.telefono = "555-9999"
    print(f"   Teléfono después: {huesped2.telefono}")
    print()
    
    # 6. MÉTODO actualizar_telefono()
    print("6. PROBANDO actualizar_telefono()")
    huesped1.actualizar_telefono("555-0000")
    print()
    
    # 7. GETTERS DE HABITACIÓN
    print("7. PROBANDO GETTERS DE HABITACIÓN")
    print(f"   Número: {hab1.numero}")
    print(f"   Precio/noche: ${hab1.precio_noche}")
    print(f"   Estado: {hab1.estado}")
    print()
    
    # 8. MÉTODO cambiar_estado()
    print("8. PROBANDO cambiar_estado()")
    hab3.cambiar_estado("mantenimiento")
    print()
    
    # 9. MÉTODO buscar_habitacion()
    print("9. PROBANDO buscar_habitacion()")
    hotel.buscar_habitacion(102)
    hotel.buscar_habitacion(999)
    print()
    
    # 10. CREAR RESERVA
    print("10. CREANDO RESERVA")
    reserva1 = hotel.crear_reserva(huesped1, 101, 3)
    print()
    
    # 11. GETTERS DE RESERVA
    print("11. PROBANDO GETTERS DE RESERVA")
    print(f"   Código: {reserva1.codigo}")
    print(f"   Huésped: {reserva1.huesped.nombre}")
    print(f"   Habitación: {reserva1.habitacion.numero}")
    print(f"   Días: {reserva1.dias}")
    print()
    
    # 12. MÉTODO calcular_costo_total()
    print("12. PROBANDO calcular_costo_total()")
    reserva1.calcular_costo_total()
    
    # 13. SETTER DE DÍAS Y RECALCULAR
    print("13. MODIFICANDO DÍAS CON SETTER")
    print(f"   Días antes: {reserva1.dias}")
    reserva1.dias = 5
    print(f"   Días después: {reserva1.dias}")
    reserva1.calcular_costo_total()
    
    # 14. CREAR OTRA RESERVA
    print("14. CREANDO OTRA RESERVA")
    reserva2 = hotel.crear_reserva(huesped2, 102, 2)
    reserva2.calcular_costo_total()
    
    # 15. INTENTAR RESERVAR HABITACIÓN OCUPADA
    print("15. INTENTANDO RESERVAR HABITACIÓN OCUPADA")
    hotel.crear_reserva(huesped1, 101, 1)
    print()
    
    print("="*50)
    print(" PRUEBA COMPLETADA")
    print("="*50 + "\n")


if __name__ == "__main__":
    main()

