from dao.dispositivo_dao import DispositivoDAO
from dominio.dispositivo import Dispositivo

class GestorDispositivos:
    def __init__(self):
        self.d_dao = DispositivoDAO()

    def agregar_dispositivo(self, nombre, tipo, marca, estado, id_usuario):
        return self.d_dao.create_device(Dispositivo(None, nombre, tipo, marca, estado, id_usuario, []))

    def editar_dispositivo(self, dispositivo):
        return self.d_dao.update_device(dispositivo)

    def eliminar_dispositivo(self, id):
        self.d_dao.delete_device(id)

    def buscar_dispositivo(self, id):
        dispositivo = self.d_dao.get_device(id)
        return dispositivo

    def listar_dispositivos(self):
        dispositivos = self.d_dao.get_all()
        for d in dispositivos:
            print(f"[{d.id}] {d.nombre} | {d.tipo} | {d.marca} | {d.estado} | usuario:{d.idUsuario}")

