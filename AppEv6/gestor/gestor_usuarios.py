from dao.usuario_dao import UsuarioDAO
from dominio.usuario import Usuario

class GestorUsuarios:
    def __init__(self):
        self.u_dao = UsuarioDAO()

    def registrar_usuario(self):
        nombre = input("Nombre: ").strip()
        email = input("Email: ").strip()
        contrasena = input("Contraseña: ").strip()
        usuario = Usuario(None, nombre, email, contrasena, "estandar")
        uid = self.u_dao.create(usuario)
        print(f"Usuario creado ID {uid}")

    def iniciar_sesion(self, email, contrasena):
        for u in self.u_dao.get_all():
            if u.email == email and u.contrasena == contrasena:
                print(f"Bienvenido {u.nombre} ({u.rol})")
                return u
        print("Credenciales inválidas")
        return None

    def modificar_rol(self, id_usuario, nuevo_rol):
        self.u_dao.update_rol_user(id_usuario, nuevo_rol)

    def eliminar_usuario(self, id_usuario):
        self.u_dao.delete(id_usuario)

    def listar_usuarios(self):
        usuarios = self.u_dao.get_all()
        for usuario in usuarios:
            print(usuario.verDatosusuario())