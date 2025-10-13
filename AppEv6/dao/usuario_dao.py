import mysql.connector
from conn.db_conn import ConexionDB
from dominio.usuario import Usuario
from dao.interfaces.i_usuario_dao import IUsuarioDAO

class UsuarioDAO(IUsuarioDAO):

    def __init__(self):
        self._db = ConexionDB()

    def create(self, usuario: Usuario) -> int:
        try:
            conn = self._db.conectar()
            cursor = conn.cursor()
            query = "INSERT INTO Usuario (nombre, correo, contraseña, rol) VALUES (%s, %s, %s, %s)"
            cursor.execute(query, (usuario.nombre, usuario.email, usuario.contrasena, usuario.rol))
            conn.commit()
            return cursor.lastrowid
        except mysql.connector.Error as err:
            print(f"Error al crear usuario: {err}")
            return -1
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()

    def get_user(self, id_usuario: int):
        try:
            conn = self._db.conectar()
            cursor = conn.cursor()
            query = "SELECT id_usuario, nombre, correo, contraseña, rol FROM Usuario WHERE id_usuario = %s"
            cursor.execute(query, (id_usuario,))
            row = cursor.fetchone()
            if row:
                return Usuario(row[0], row[1], row[2], row[3], row[4])
            return None
        except mysql.connector.Error as err:
            print(f"Error al obtener usuario: {err}")
            return None
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()

    def get_all(self):
        try:
            conn = self._db.conectar()
            cursor = conn.cursor()
            cursor.execute("SELECT id_usuario, nombre, correo, contraseña, rol FROM Usuario")
            rows = cursor.fetchall()
            usuarios = [Usuario(r[0], r[1], r[2], r[3], r[4]) for r in rows]
            return usuarios
        except mysql.connector.Error as err:
            print(f"Error al listar usuarios: {err}")
            return []
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()

    def update(self, usuario: Usuario):
        try:
            conn = self._db.conectar()
            cursor = conn.cursor()
            query = "UPDATE Usuario SET nombre=%s, correo=%s, contraseña=%s, rol=%s WHERE id_usuario=%s"
            cursor.execute(query, (usuario.nombre, usuario.email, usuario.contrasena, usuario.rol, usuario.idUsuario))
            conn.commit()
        except mysql.connector.Error as err:
            print(f"Error al actualizar usuario: {err}")
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()

    def delete(self, id_usuario: int):
        try:
            conn = self._db.conectar()
            cursor = conn.cursor()
            query = "DELETE FROM Usuario WHERE id_usuario=%s"
            cursor.execute(query, (id_usuario,))
            conn.commit()
        except mysql.connector.Error as err:
            print(f"Error al eliminar usuario: {err}")
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()

    def update_rol_user(self, id_usuario: int, nuevo_rol: str) -> bool:
        try:
            conn = self._db.conectar()
            cursor = conn.cursor()
            query = "UPDATE Usuario SET rol=%s WHERE id_usuario=%s"
            cursor.execute(query, (nuevo_rol, id_usuario))
            conn.commit()
            return cursor.rowcount > 0
        except mysql.connector.Error as err:
            print(f"Error al actualizar rol de usuario: {err}")
            return False
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()

    def get_by_email(self, email: str):
        try:
            conn = self._db.conectar()
            cursor = conn.cursor()
            query = "SELECT idUsuario, nombre, correo, contraseña, rol FROM Usuario WHERE correo=%s"
            cursor.execute(query, (email,))
            row = cursor.fetchone()
            if row:
                return Usuario(row[0], row[1], row[2], row[3], row[4])
            return None
        except mysql.connector.Error as err:
            print(f"Error al buscar usuario por email: {err}")
            return None
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()