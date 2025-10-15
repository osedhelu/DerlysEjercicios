# 📋 Sistema de Gestión de Tareas

Sistema simple de gestión de tareas y proyectos con 4 clases.

## 📁 Archivos

- `Usuario.py` - Clase Usuario
- `Tarea.py` - Clase Tarea
- `Proyecto.py` - Clase Proyecto
- `Manager.py` - Clase Manager
- `main.py` - Pruebas del sistema

## 🏗️ Clases

### Usuario
- **Atributos**: `nombre`, `rol`
- **Método**: `asignar_rol(nuevo_rol)`
- **Relación**: N:1 con Tarea

### Tarea
- **Atributos**: `descripcion`, `prioridad`, `completada`
- **Método**: `marcar_completada()`
- **Relación**: 1:1 con Usuario

### Proyecto
- **Atributos**: `nombre`, `fecha_limite`
- **Método**: `añadir_tarea(tarea)`
- **Relación**: 1:N con Tarea

### Manager
- **Atributos**: `nombre`, `area`
- **Método**: `verificar_progreso(proyecto)`
- **Relación**: 1:1 con Proyecto

## 🚀 Ejecutar

```bash
cd Sistema_Tareas
python main.py
```

