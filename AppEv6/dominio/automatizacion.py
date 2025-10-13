class Automatizacion:
    def __init__(self, id, nombre,hora, nombre_accion, dispositivos):
        self.id = id
        self.nombre = nombre
        self.hora = hora
        self.nombre_accion = nombre_accion
        self.dispositivos = dispositivos

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value: int):
        self._id = value

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, value: str):
        if not value:
            raise ValueError("El nombre no puede ser vacío")
        self._nombre = value

    @property
    def hora(self):
        return self._hora

    @hora.setter
    def hora(self, value: str):
        self._hora = value

    @property
    def nombre_accion(self):
        return self._nombre_accion

    @nombre_accion.setter
    def nombre_accion(self, value: str):
        self._nombre_accion = value

    @property
    def dispositivos(self):
        return list(self._dispositivos)
    
    def ejecutar(self):
        if self.condicion():
            self.accion()

    def mostrarDetalles(self):
        dispositivos_nombres = [dispositivo.nombre for dispositivo in self.dispositivos] if self.dispositivos else ["Ninguno"]
        return f"ID: {self.id}, Nombre: {self.nombre}, Hora: {self.hora}, Acción: {self.nombre_accion}, Dispositivos: {', '.join(dispositivos_nombres)}"
