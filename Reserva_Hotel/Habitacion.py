class Habitacion:
    """Unidad física a reservar."""
    
    def __init__(self, numero: int, precio_noche: float, estado: str = "disponible"):
        self._numero = numero
        self._precio_noche = precio_noche
        self._estado = estado
        self._reserva_actual = None  # Relación 1:1 con Reserva
    
    # GETTERS
    @property
    def numero(self):
        return self._numero
    
    @property
    def precio_noche(self):
        return self._precio_noche
    
    @property
    def estado(self):
        return self._estado
    
    @property
    def reserva_actual(self):
        return self._reserva_actual
    
    # SETTERS
    @precio_noche.setter
    def precio_noche(self, valor: float):
        self._precio_noche = valor
    
    @estado.setter
    def estado(self, valor: str):
        self._estado = valor
    
    # MÉTODO REQUERIDO
    def cambiar_estado(self, nuevo_estado: str):
        """Cambia el estado de la habitación"""
        self._estado = nuevo_estado
        print(f"✅ Habitación {self._numero} → {nuevo_estado}")
    
    def asignar_reserva(self, reserva):
        self._reserva_actual = reserva
        self._estado = "ocupada"
    
    def liberar(self):
        self._reserva_actual = None
        self._estado = "disponible"
    
    def __str__(self):
        return f"Habitación {self._numero} - ${self._precio_noche}/noche ({self._estado})"

