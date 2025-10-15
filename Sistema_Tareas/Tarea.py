class Tarea:
    """Unidad de trabajo a completar."""
    
    def __init__(self, descripcion: str, prioridad: str, completada: bool = False):
        self._descripcion = descripcion
        self._prioridad = prioridad
        self._completada = completada
        self._usuario_asignado = None  # Relación 1:1 con Usuario
    
    # GETTERS
    @property
    def descripcion(self):
        return self._descripcion
    
    @property
    def prioridad(self):
        return self._prioridad
    
    @property
    def completada(self):
        return self._completada
    
    @property
    def usuario_asignado(self):
        return self._usuario_asignado
    
    # SETTERS
    @descripcion.setter
    def descripcion(self, valor: str):
        self._descripcion = valor
    
    @prioridad.setter
    def prioridad(self, valor: str):
        self._prioridad = valor
    
    @completada.setter
    def completada(self, valor: bool):
        self._completada = valor
    
    # MÉTODO REQUERIDO
    def marcar_completada(self):
        """Marca la tarea como completada"""
        self._completada = True
        print(f"✅ Tarea completada: {self._descripcion}")
    
    def asignar_usuario(self, usuario):
        self._usuario_asignado = usuario
        usuario.agregar_tarea(self)
    
    def __str__(self):
        estado = "✓" if self._completada else "✗"
        return f"[{estado}] {self._descripcion} (Prioridad: {self._prioridad})"

