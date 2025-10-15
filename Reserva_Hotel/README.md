# 🏨 Sistema de Reservas de Hotel

Sistema simple de gestión de reservas de hotel con 4 clases.

## 📁 Archivos

- `Huesped.py` - Clase Huésped
- `Habitacion.py` - Clase Habitación
- `Reserva.py` - Clase Reserva
- `Hotel.py` - Clase Hotel
- `main.py` - Pruebas del sistema

## 🏗️ Clases

### Huesped
- **Atributos**: `nombre`, `telefono`
- **Método**: `actualizar_telefono()`
- **Relación**: 1:N con Reserva

### Habitacion
- **Atributos**: `numero`, `precio_noche`, `estado`
- **Método**: `cambiar_estado()`
- **Relación**: 1:1 con Reserva

### Reserva
- **Atributos**: `codigo`, `dias`
- **Método**: `calcular_costo_total()`
- **Relaciones**: N:1 con Huesped, 1:1 con Habitacion

### Hotel
- **Atributos**: `nombre`, `habitaciones`
- **Método**: `buscar_habitacion(numero)`
- **Relación**: N:1 con Habitacion

## 🚀 Ejecutar

```bash
cd Reserva_Hotel
python main.py
```

