class Vehiculo:
    """Clase que representa un vehículo disponible para alquiler."""

    def __init__(self, placa: str, marca: str, modelo: str, disponible: bool = True):
        self._placa = placa
        self._marca = marca
        self._modelo = modelo
        self._disponible = disponible
        self._alquiler_actual = None  # Relación 1:1 con Alquiler

    # GETTERS
    @property
    def placa(self):
        """Getter: Retorna la placa (solo lectura)"""
        return self._placa

    @property
    def marca(self):
        """Getter: Retorna la marca"""
        return self._marca

    @property
    def modelo(self):
        """Getter: Retorna el modelo"""
        return self._modelo

    @property
    def disponible(self):
        """Getter: Retorna si está disponible"""
        return self._disponible

    @property
    def alquiler_actual(self):
        """Getter: Retorna el alquiler actual"""
        return self._alquiler_actual

    # SETTERS
    @marca.setter
    def marca(self, valor: str):
        """Setter: Modifica la marca"""
        if not valor:
            raise ValueError("La marca no puede estar vacía")
        self._marca = valor

    @disponible.setter
    def disponible(self, valor: bool):
        """Setter: Modifica la disponibilidad"""
        if not isinstance(valor, bool):
            raise TypeError("Disponible debe ser True o False")
        self._disponible = valor

    # MÉTODO REQUERIDO
    def actualizar_disponibilidad(self, disponible: bool):
        """Actualiza el estado de disponibilidad del vehículo"""
        self._disponible = disponible
        estado = "DISPONIBLE" if disponible else "NO DISPONIBLE"
        print(f"✅ Vehículo {self._placa} → {estado}")

    def asignar_alquiler(self, alquiler):
        """Asigna un alquiler al vehículo"""
        self._alquiler_actual = alquiler
        self._disponible = False

    def liberar_alquiler(self):
        """Libera el vehículo del alquiler"""
        self._alquiler_actual = None
        self._disponible = True

    def __str__(self):
        estado = "Disponible" if self._disponible else "No disponible"
        return f"Vehículo: {self._marca} {self._modelo} ({self._placa}) - {estado}"
