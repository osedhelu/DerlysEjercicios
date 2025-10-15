# 🚗 Sistema de Alquiler de Vehículos

Sistema simple de alquiler de vehículos con 4 clases.

## 📁 Archivos

- `Cliente.py` - Clase Cliente
- `Vehiculo.py` - Clase Vehículo  
- `Alquiler.py` - Clase Alquiler
- `Sucursal.py` - Clase Sucursal
- `main.py` - Pruebas del sistema

## 🏗️ Clases

### Cliente
- **Atributos**: `dni`, `licencia_valida`
- **Método**: `renovar_licencia(nueva_fecha)`
- **Relación**: 1:N con Alquiler

### Vehiculo
- **Atributos**: `placa`, `marca`, `disponible`
- **Método**: `actualizar_disponibilidad(disponible)`
- **Relación**: 1:1 con Alquiler

### Alquiler
- **Atributos**: `id_transaccion`, `costo_dia`, `dias`
- **Método**: `finalizar_alquiler(kilometros)`
- **Relaciones**: N:1 con Cliente, 1:1 con Vehiculo

### Sucursal
- **Atributos**: `nombre`, `ubicacion`
- **Método**: `registrar_devolucion(vehiculo)`
- **Relación**: 1:N con Vehiculo

## 🚀 Ejecutar

```bash
cd Alquiler_Vehiculos
python main.py
```

