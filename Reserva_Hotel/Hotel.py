class Hotel:
    """Sistema central del hotel."""
    
    def __init__(self, nombre: str):
        self._nombre = nombre
        self._habitaciones = []  # Relación N:1 con Habitacion
        self._reservas = []
    
    # GETTERS
    @property
    def nombre(self):
        return self._nombre
    
    @property
    def habitaciones(self):
        return self._habitaciones
    
    @property
    def reservas(self):
        return self._reservas
    
    # SETTERS
    @nombre.setter
    def nombre(self, valor: str):
        self._nombre = valor
    
    # MÉTODO REQUERIDO
    def buscar_habitacion(self, numero: int):
        """Busca una habitación por su número"""
        for habitacion in self._habitaciones:
            if habitacion.numero == numero:
                print(f"✅ Habitación encontrada: {habitacion}")
                return habitacion
        print(f"❌ Habitación {numero} no encontrada")
        return None
    
    def agregar_habitacion(self, habitacion):
        self._habitaciones.append(habitacion)
        print(f"✅ Habitación {habitacion.numero} agregada al hotel")
    
    def crear_reserva(self, huesped, numero_habitacion: int, dias: int):
        from Reserva import Reserva
        
        habitacion = self.buscar_habitacion(numero_habitacion)
        if not habitacion:
            return None
        
        if habitacion.estado != "disponible":
            print(f"❌ Habitación {numero_habitacion} no disponible")
            return None
        
        reserva = Reserva(huesped, habitacion, dias)
        habitacion.asignar_reserva(reserva)
        huesped.agregar_reserva(reserva)
        self._reservas.append(reserva)
        
        print(f"✅ Reserva creada: {reserva.codigo}")
        return reserva
    
    def __str__(self):
        return f"Hotel: {self._nombre} (Habitaciones: {len(self._habitaciones)})"

