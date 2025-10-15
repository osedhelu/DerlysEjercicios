class Usuario:
    """Usuario que crea o completa tareas."""
    
    def __init__(self, nombre: str, rol: str):
        self._nombre = nombre
        self._rol = rol
        self._tareas = []  # Relación N:1 con Tarea
    
    # GETTERS
    @property
    def nombre(self):
        return self._nombre
    
    @property
    def rol(self):
        return self._rol
    
    @property
    def tareas(self):
        return self._tareas
    
    # SETTERS
    @nombre.setter
    def nombre(self, valor: str):
        self._nombre = valor
    
    @rol.setter
    def rol(self, valor: str):
        self._rol = valor
    
    # MÉTODO REQUERIDO
    def asignar_rol(self, nuevo_rol: str):
        """Asigna un nuevo rol al usuario"""
        self._rol = nuevo_rol
        print(f"✅ Rol actualizado a: {nuevo_rol}")
    
    def agregar_tarea(self, tarea):
        self._tareas.append(tarea)
    
    def __str__(self):
        return f"Usuario: {self._nombre} (Rol: {self._rol})"

