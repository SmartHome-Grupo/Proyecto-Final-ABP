class Dispositivo:
    def __init__(self, id, nombre, tipo, marca, estado, idUsuario, automatizaciones):
        self._id = id
        self._nombre = nombre
        self._tipo = tipo
        self._marca = marca
        self._estado = estado
        self._idUsuario = idUsuario
        self._automatizaciones = automatizaciones

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value):
        self._id = value

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, value):
        self._nombre = value

    @property
    def tipo(self):
        return self._tipo

    @tipo.setter
    def tipo(self, value):
        self._tipo = value

    @property
    def marca(self):
        return self._marca

    @marca.setter
    def marca(self, value):
        self._marca = value

    @property
    def estado(self):
        return self._estado

    @estado.setter
    def estado(self, value):
        self._estado = value

    @property
    def idUsuario(self):
        return self._idUsuario

    @idUsuario.setter
    def idUsuario(self, value):
        self._idUsuario = value

    @property
    def automatizaciones(self):
        return self._automatizaciones

    @automatizaciones.setter
    def automatizaciones(self, value):
        self._automatizaciones = value

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, value):
        self._nombre = value

    @property
    def idUsuario(self):
        return self._idUsuario

    @idUsuario.setter
    def idUsuario(self, value):
        self._idUsuario = value

    def encender(self):
        self.estado = "encendido"

    def apagar(self):
        self.estado = "apagado"

    def obtenerEstado(self):
        return self.estado
    
    def agregarAutomatizacion(self, automatizacion):
        self._automatizaciones.append(automatizacion)

    def eliminarAutomatizacion(self, automatizacion):
        if automatizacion in self._automatizaciones:
            self._automatizaciones.remove(automatizacion)
    
    def listarAutomatizaciones(self):
        return self._automatizaciones
    
    def ejecutarAutomatizacion(self, automatizacion):
        if automatizacion in self.automatizaciones:
            automatizacion.ejecutar()  