class Huesped:
    """Persona que realiza la reserva."""
    
    def __init__(self, nombre: str, telefono: str):
        self._nombre = nombre
        self._telefono = telefono
        self._reservas = []  # Relación 1:N con Reserva
    
    # GETTERS
    @property
    def nombre(self):
        return self._nombre
    
    @property
    def telefono(self):
        return self._telefono
    
    @property
    def reservas(self):
        return self._reservas
    
    # SETTERS
    @nombre.setter
    def nombre(self, valor: str):
        self._nombre = valor
    
    @telefono.setter
    def telefono(self, valor: str):
        self._telefono = valor
    
    # MÉTODO REQUERIDO
    def actualizar_telefono(self, nuevo_telefono: str):
        """Actualiza el teléfono del huésped"""
        self._telefono = nuevo_telefono
        print(f"✅ Teléfono actualizado a: {nuevo_telefono}")
    
    def agregar_reserva(self, reserva):
        self._reservas.append(reserva)
    
    def __str__(self):
        return f"Huésped: {self._nombre} (Tel: {self._telefono})"

