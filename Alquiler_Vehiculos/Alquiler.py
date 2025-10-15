from datetime import datetime


class Alquiler:
    """Clase que representa una transacción de alquiler."""

    _contador_id = 1000  # Contador para IDs únicos

    def __init__(self, cliente, vehiculo, costo_dia: float, dias: int):
        self._id_transaccion = f"ALQ-{Alquiler._contador_id}"
        Alquiler._contador_id += 1

        self._cliente = cliente
        self._vehiculo = vehiculo
        self._costo_dia = costo_dia
        self._dias = dias
        self._fecha_inicio = datetime.now()
        self._activo = True

    # GETTERS
    @property
    def id_transaccion(self):
        """Getter: Retorna el ID (solo lectura)"""
        return self._id_transaccion

    @property
    def cliente(self):
        """Getter: Retorna el cliente"""
        return self._cliente

    @property
    def vehiculo(self):
        """Getter: Retorna el vehículo"""
        return self._vehiculo

    @property
    def costo_dia(self):
        """Getter: Retorna el costo por día"""
        return self._costo_dia

    @property
    def dias(self):
        """Getter: Retorna los días"""
        return self._dias

    @property
    def fecha_inicio(self):
        """Getter: Retorna la fecha de inicio"""
        return self._fecha_inicio

    @property
    def activo(self):
        """Getter: Retorna si está activo"""
        return self._activo

    @property
    def costo_total(self):
        """Getter: Calcula el costo total"""
        return self._costo_dia * self._dias

    # SETTERS
    @costo_dia.setter
    def costo_dia(self, valor: float):
        """Setter: Modifica el costo por día"""
        if valor <= 0:
            raise ValueError("El costo debe ser mayor a 0")
        self._costo_dia = valor

    @dias.setter
    def dias(self, valor: int):
        """Setter: Modifica los días"""
        if valor <= 0:
            raise ValueError("Los días deben ser mayor a 0")
        self._dias = valor

    # MÉTODO REQUERIDO
    def finalizar_alquiler(self, kilometros: int):
        """Finaliza el alquiler registrando los kilómetros recorridos"""
        if not self._activo:
            print("❌ Este alquiler ya fue finalizado")
            return

        self._activo = False
        self._vehiculo.liberar_alquiler()

        print(f"\n✅ ALQUILER FINALIZADO - {self._id_transaccion}")
        print(f"Cliente: {self._cliente.nombre}")
        print(f"Vehículo: {self._vehiculo.marca} {self._vehiculo.modelo}")
        print(f"Kilómetros recorridos: {kilometros} km")
        print(f"Costo total: ${self.costo_total:.2f}\n")

    def __str__(self):
        estado = "ACTIVO" if self._activo else "FINALIZADO"
        return (
            f"Alquiler {self._id_transaccion} - {estado}\n"
            f"  Cliente: {self._cliente.nombre}\n"
            f"  Vehículo: {self._vehiculo.placa}\n"
            f"  Costo: ${self.costo_total:.2f}"
        )
