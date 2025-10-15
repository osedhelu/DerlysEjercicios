from datetime import datetime


class Cliente:
    """Clase que representa a un cliente que realiza alquileres."""

    def __init__(self, dni: str, nombre: str, licencia_valida: datetime):
        self._dni = dni
        self._nombre = nombre
        self._licencia_valida = licencia_valida
        self._alquileres = []  # Relación 1:N con Alquiler

    # GETTERS
    @property
    def dni(self):
        """Getter: Retorna el DNI (solo lectura)"""
        return self._dni

    @property
    def nombre(self):
        """Getter: Retorna el nombre"""
        return self._nombre

    @property
    def licencia_valida(self):
        """Getter: Retorna la fecha de validez de la licencia"""
        return self._licencia_valida

    @property
    def alquileres(self):
        """Getter: Retorna lista de alquileres"""
        return self._alquileres

    # SETTERS
    @nombre.setter
    def nombre(self, valor: str):
        """Setter: Modifica el nombre con validación"""
        if not valor:
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = valor

    @licencia_valida.setter
    def licencia_valida(self, valor: datetime):
        """Setter: Modifica la fecha de licencia"""
        self._licencia_valida = valor

    # MÉTODO REQUERIDO
    def renovar_licencia(self, nueva_fecha: datetime):
        """Renueva la licencia con una nueva fecha"""
        self._licencia_valida = nueva_fecha
        print(f"✅ Licencia renovada hasta: {nueva_fecha.strftime('%d/%m/%Y')}")

    def agregar_alquiler(self, alquiler):
        """Agrega un alquiler a la lista"""
        self._alquileres.append(alquiler)

    def __str__(self):
        return f"Cliente: {self._nombre} (DNI: {self._dni})"
