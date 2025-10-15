class Sucursal:
    """Clase que representa una sucursal de alquiler de vehículos."""

    def __init__(self, nombre: str, ubicacion: str):
        self._nombre = nombre
        self._ubicacion = ubicacion
        self._vehiculos = []  # Relación 1:N con Vehiculo
        self._alquileres = []

    # GETTERS
    @property
    def nombre(self):
        """Getter: Retorna el nombre"""
        return self._nombre

    @property
    def ubicacion(self):
        """Getter: Retorna la ubicación"""
        return self._ubicacion

    @property
    def vehiculos(self):
        """Getter: Retorna la lista de vehículos"""
        return self._vehiculos

    @property
    def alquileres(self):
        """Getter: Retorna la lista de alquileres"""
        return self._alquileres

    # SETTERS
    @nombre.setter
    def nombre(self, valor: str):
        """Setter: Modifica el nombre"""
        if not valor:
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = valor

    @ubicacion.setter
    def ubicacion(self, valor: str):
        """Setter: Modifica la ubicación"""
        if not valor:
            raise ValueError("La ubicación no puede estar vacía")
        self._ubicacion = valor

    # MÉTODOS
    def agregar_vehiculo(self, vehiculo):
        """Agrega un vehículo a la sucursal"""
        self._vehiculos.append(vehiculo)
        print(f"✅ Vehículo {vehiculo.placa} agregado")

    def crear_alquiler(self, cliente, vehiculo, costo_dia: float, dias: int):
        """Crea un nuevo alquiler"""
        from Alquiler import Alquiler

        if not vehiculo.disponible:
            print(f"❌ El vehículo {vehiculo.placa} no está disponible")
            return None

        alquiler = Alquiler(cliente, vehiculo, costo_dia, dias)
        vehiculo.asignar_alquiler(alquiler)
        cliente.agregar_alquiler(alquiler)
        self._alquileres.append(alquiler)

        print(f"\n✅ ALQUILER CREADO - {alquiler.id_transaccion}")
        print(f"Cliente: {cliente.nombre}")
        print(f"Vehículo: {vehiculo.placa}")
        print(f"Costo total: ${alquiler.costo_total:.2f}\n")

        return alquiler

    # MÉTODO REQUERIDO
    def registrar_devolucion(self, vehiculo):
        """Registra la devolución de un vehículo"""
        alquiler = vehiculo.alquiler_actual

        if not alquiler:
            print(f"❌ El vehículo {vehiculo.placa} no tiene alquiler activo")
            return

        print(f"📦 Registrando devolución del vehículo {vehiculo.placa}")
        alquiler.finalizar_alquiler(kilometros=1000)  # Ejemplo: 1000 km
        print(f"✅ Devolución registrada en {self._nombre}")

    def __str__(self):
        return f"Sucursal: {self._nombre}\n  Ubicación: {self._ubicacion}\n  Vehículos: {len(self._vehiculos)}"
