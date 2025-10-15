from datetime import datetime


class Proyecto:
    """Contenedor de muchas tareas."""

    def __init__(self, nombre: str, fecha_limite: datetime):
        self._nombre = nombre
        self._fecha_limite = fecha_limite
        self._tareas = []  # Relación 1:N con Tarea

    # GETTERS
    @property
    def nombre(self):
        return self._nombre

    @property
    def fecha_limite(self):
        return self._fecha_limite

    @property
    def tareas(self):
        return self._tareas

    # SETTERS
    @nombre.setter
    def nombre(self, valor: str):
        self._nombre = valor

    @fecha_limite.setter
    def fecha_limite(self, valor: datetime):
        self._fecha_limite = valor

    # MÉTODO REQUERIDO
    def anadir_tarea(self, tarea):
        """Añade una tarea al proyecto"""
        self._tareas.append(tarea)
        print(f"✅ Tarea añadida al proyecto: {tarea.descripcion}")

    def __str__(self):
        return f"Proyecto: {self._nombre} (Tareas: {len(self._tareas)})"
