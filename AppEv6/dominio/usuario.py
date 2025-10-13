class Usuario:
    def __init__(self, idUsuario, nombre, email, contrasena, rol):
        self._idUsuario = idUsuario
        self._nombre = nombre
        self._email = email
        self._contrasena = contrasena
        self._rol = rol

    @property
    def idUsuario(self):
        return self._idUsuario

    @idUsuario.setter
    def idUsuario(self, value):
        self._idUsuario = value

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, value):
        self._nombre = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        self._email = value

    @property
    def contrasena(self):
        return self._contrasena

    @contrasena.setter
    def contrasena(self, value):
        self._contrasena = value

    @property
    def rol(self):
        return self._rol

    @rol.setter
    def rol(self, value):
        self._rol = value

    def verDatosusuario(self):
        return f"ID: {self.idUsuario}, Nombre: {self.nombre}, Email: {self.email}, Rol: {self.rol}"

    def conocerRol(self):
        return self.rol
