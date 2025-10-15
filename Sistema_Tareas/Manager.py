from Sistema_Tareas import Proyecto


class Manager:
    """Gestor del proyecto."""

    def __init__(self, nombre: str, area: str):
        self._nombre = nombre
        self._area = area
        self._proyecto: Proyecto = None  # Relación 1:1 con Proyecto

    # GETTERS
    @property
    def nombre(self):
        return self._nombre

    @property
    def area(self):
        return self._area

    @property
    def proyecto(self):
        return self._proyecto

    # SETTERS
    @nombre.setter
    def nombre(self, valor: str):
        self._nombre = valor

    @area.setter
    def area(self, valor: str):
        self._area = valor

    # MÉTODO REQUERIDO
    def verificar_progreso(self, proyecto: Proyecto):
        """Verifica el progreso del proyecto"""
        total = len(proyecto.tareas)
        completadas = sum(1 for t in proyecto.tareas if t.completada)
        porcentaje = (completadas / total * 100) if total > 0 else 0

        print(f"\n📊 PROGRESO DEL PROYECTO: {proyecto.nombre}")
        print(f"   Total de tareas: {total}")
        print(f"   Completadas: {completadas}")
        print(f"   Progreso: {porcentaje:.1f}%\n")

    def asignar_proyecto(self, proyecto):
        self._proyecto = proyecto

    def __str__(self):
        return f"Manager: {self._nombre} (Área: {self._area})"
