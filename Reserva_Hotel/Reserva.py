class Reserva:
    """Registro de la transacción."""
    
    _contador_codigo = 1000
    
    def __init__(self, huesped, habitacion, dias: int):
        self._codigo = f"RES-{Reserva._contador_codigo}"
        Reserva._contador_codigo += 1
        
        self._huesped = huesped
        self._habitacion = habitacion
        self._dias = dias
    
    # GETTERS
    @property
    def codigo(self):
        return self._codigo
    
    @property
    def huesped(self):
        return self._huesped
    
    @property
    def habitacion(self):
        return self._habitacion
    
    @property
    def dias(self):
        return self._dias
    
    # SETTERS
    @dias.setter
    def dias(self, valor: int):
        self._dias = valor
    
    # MÉTODO REQUERIDO
    def calcular_costo_total(self):
        """Calcula el costo total de la reserva"""
        total = self._habitacion.precio_noche * self._dias
        print(f"\n💰 COSTO TOTAL - {self._codigo}")
        print(f"   Habitación: {self._habitacion.numero}")
        print(f"   Precio por noche: ${self._habitacion.precio_noche}")
        print(f"   Días: {self._dias}")
        print(f"   TOTAL: ${total:.2f}\n")
        return total
    
    def __str__(self):
        return f"Reserva {self._codigo} - {self._huesped.nombre} - Hab. {self._habitacion.numero}"

