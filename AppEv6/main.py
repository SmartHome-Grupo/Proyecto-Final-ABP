from dao.usuario_dao import UsuarioDAO
from dao.dispositivo_dao import DispositivoDAO
from dominio.dispositivo import Dispositivo
from gestor.gestor_usuarios import GestorUsuarios
from gestor.gestor_dispositivos import GestorDispositivos

u_dao = UsuarioDAO()
d_dao = DispositivoDAO()
gestion_usuarios = GestorUsuarios()
gestion_dispositivos = GestorDispositivos()

def registrar():
    gestion_usuarios.registrar_usuario()

def login():
    email = input("Email: ").strip()
    password = input("Contraseña: ").strip()
    return gestion_usuarios.iniciar_sesion(email, password)

def menu_usuario(u):
    while True:
        print("\n1) Ver mis datos\n2) Ver mis dispositivos\n0) Cerrar sesión")
        op = input("Opción: ").strip()
        if op == "1":
            print(u.verDatosusuario())
        elif op == "2":
            dispositivos = [d for d in d_dao.get_all() if d.idUsuario == u.idUsuario]
            if not dispositivos:
                print("Sin dispositivos")
            else:
                for d in dispositivos:
                    print(f"[{d.id}] {d.nombre} | {d.tipo} | {d.marca} | {d.estado}")
        elif op == "0":
            break
        else:
            print("Opción inválida")

def crud_dispositivos():
    while True:
        print("\n1) Listar\n2) Crear\n3) Editar\n4) Eliminar\n0) Volver")
        op = input("Opción: ").strip()
        if op == "1":
            gestion_dispositivos.listar_dispositivos()
        elif op == "2":
            nombre = input("Nombre: ").strip()
            tipo = input("Tipo: ").strip()
            marca = input("Marca: ").strip()
            estado = input("Estado(encendido/apagado): ").strip()
            if estado not in ("encendido","apagado"):
                print("Estado inválido"); return
            try:
                id_usuario = int(input("ID Usuario: ").strip())
            except:
                print("ID inválido"); continue
            nuevo_dispositivo_id = gestion_dispositivos.agregar_dispositivo(nombre, tipo, marca, estado, id_usuario)
            print(f"Creado ID {nuevo_dispositivo_id}")
        elif op == "3":
            try:
                idd = int(input("ID a editar: ").strip())
            except:
                print("ID inválido"); continue
            dispositivo = gestion_dispositivos.buscar_dispositivo(idd)
            if not dispositivo:
                print("No existe"); continue
            nombre = input(f"Nombre ({dispositivo.nombre}): ").strip() or dispositivo.nombre
            tipo = input(f"Tipo ({dispositivo.tipo}): ").strip() or dispositivo.tipo
            marca = input(f"Marca ({dispositivo.marca}): ").strip() or dispositivo.marca
            estado = input(f"Estado ({dispositivo.estado}): ").strip() or dispositivo.estado
            id_usuario = input(f"ID Usuario ({dispositivo.idUsuario}): ").strip()
            dispositivo.nombre, dispositivo.tipo, dispositivo.marca, dispositivo.estado = nombre, tipo, marca, estado
            if id_usuario:
                try: dispositivo.idUsuario = int(id_usuario)
                except: pass
            gestion_dispositivos.editar_dispositivo(dispositivo)
            print("Actualizado")
        elif op == "4":
            try:
                idd = int(input("ID a eliminar: ").strip())
            except:
                print("ID inválido"); continue
            gestion_dispositivos.eliminar_dispositivo(idd)
            print("Eliminado")
        elif op == "0":
            break
        else:
            print("Opción inválida")

def cambiar_rol():
    try:
        id_usuario = int(input("ID usuario: ").strip())
    except:
        print("ID inválido"); return
    nuevo = input("Nuevo rol (admin/estandar): ").strip().lower()
    if nuevo not in ("admin","estandar"):
        print("Rol inválido"); return
    gestion_usuarios.modificar_rol(id_usuario, nuevo)
    print("Rol actualizado")

def menu_admin(u):
    while True:
        print("\n1) Gestionar dispositivos (CRUD)\n2) Cambiar rol de usuario\n0) Cerrar sesión")
        op = input("Opción: ").strip()
        if op == "1":
            crud_dispositivos()
        elif op == "2":
            cambiar_rol()
        elif op == "0":
            break
        else:
            print("Opción inválida")

def main():
    while True:
        print("\n1) Registrar usuario estándar\n2) Iniciar sesión\n0) Salir")
        op = input("Opción: ").strip()
        if op == "1":
            registrar()
        elif op == "2":
            u = login()
            if u:
                if u.rol == "admin":
                    menu_admin(u)
                else:
                    menu_usuario(u)
        elif op == "0":
            break
        else:
            print("Opción inválida")

if __name__ == "__main__":
    main()
