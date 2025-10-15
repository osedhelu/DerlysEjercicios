"""Prueba del sistema de tareas."""

from datetime import datetime, timedelta
from Usuario import Usuario
from Tarea import Tarea
from Proyecto import Proyecto
from Manager import Manager


def main():
    print("\n" + "=" * 50)
    print("SISTEMA DE GESTIÓN DE TAREAS - PRUEBA")
    print("=" * 50 + "\n")

    # 1. CREAR USUARIOS
    print("1. CREANDO USUARIOS")
    usuario1 = Usuario("Ana García", "Desarrollador")
    usuario2 = Usuario("Carlos López", "Diseñador")
    print(usuario1)
    print(usuario2)
    print()

    # 2. PRUEBA DE GETTERS
    print("2. PROBANDO GETTERS")
    print(f"   Nombre: {usuario1.nombre}")
    print(f"   Rol: {usuario1.rol}")
    print()

    # 3. PRUEBA DE SETTERS
    print("3. PROBANDO SETTERS")
    print(f"   Rol antes: {usuario2.rol}")
    usuario2.rol = "Senior Designer"
    print(f"   Rol después: {usuario2.rol}")
    print()

    # 4. MÉTODO asignar_rol()
    print("4. PROBANDO asignar_rol()")
    usuario1.asignar_rol("Senior Developer")
    print()

    # 5. CREAR TAREAS
    print("5. CREANDO TAREAS")
    tarea1 = Tarea("Implementar login", "Alta")
    tarea2 = Tarea("Diseñar interfaz", "Media")
    tarea3 = Tarea("Escribir tests", "Alta")
    print(tarea1)
    print(tarea2)
    print(tarea3)
    print()

    # 6. GETTERS DE TAREA
    print("6. GETTERS DE TAREA")
    print(f"   Descripción: {tarea1.descripcion}")
    print(f"   Prioridad: {tarea1.prioridad}")
    print(f"   Completada: {tarea1.completada}")
    print()

    # 7. MÉTODO marcar_completada()
    print("7. PROBANDO marcar_completada()")
    tarea1.marcar_completada()
    print(f"   Estado: {tarea1.completada}")
    print()

    # 8. CREAR PROYECTO
    print("8. CREANDO PROYECTO")
    fecha_limite = datetime.now() + timedelta(days=30)
    proyecto = Proyecto("Sistema Web", fecha_limite)
    print(proyecto)
    print()

    # 9. GETTERS DE PROYECTO
    print("9. GETTERS DE PROYECTO")
    print(f"   Nombre: {proyecto.nombre}")
    print(f"   Fecha límite: {proyecto.fecha_limite.strftime('%d/%m/%Y')}")
    print()

    # 10. MÉTODO anadir_tarea()
    print("10. PROBANDO anadir_tarea()")
    proyecto.anadir_tarea(tarea1)
    proyecto.anadir_tarea(tarea2)
    proyecto.anadir_tarea(tarea3)
    print()

    # 11. CREAR MANAGER
    print("11. CREANDO MANAGER")
    manager = Manager("Roberto Sánchez", "Tecnología")
    print(manager)
    print()

    # 12. GETTERS DE MANAGER
    print("12. GETTERS DE MANAGER")
    print(f"   Nombre: {manager.nombre}")
    print(f"   Área: {manager.area}")
    print()

    # 13. MÉTODO verificar_progreso()
    print("13. PROBANDO verificar_progreso()")
    manager.verificar_progreso(proyecto)

    # 14. COMPLETAR MÁS TAREAS Y VERIFICAR
    print("14. COMPLETANDO MÁS TAREAS")
    tarea2.marcar_completada()
    manager.verificar_progreso(proyecto)

    print("=" * 50)
    print("✅ PRUEBA COMPLETADA")
    print("=" * 50 + "\n")


if __name__ == "__main__":
    main()
