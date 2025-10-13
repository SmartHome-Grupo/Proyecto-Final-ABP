import mysql.connector
from conn.db_conn import ConexionDB
from dominio.dispositivo import Dispositivo
from dao.interfaces.i_dispositivo_dao import IDispositivoDAO

class DispositivoDAO(IDispositivoDAO):

    def __init__(self):
        self._db = ConexionDB()

    def create_device(self, dispositivo: Dispositivo):
        try:
            conn = self._db.conectar()
            cursor = conn.cursor()
            query = """INSERT INTO Dispositivo (nombre, tipo, marca, estado, id_usuario)
                       VALUES (%s, %s, %s, %s, %s)"""
            cursor.execute(query, (dispositivo.nombre, dispositivo.tipo, dispositivo.marca,
                                   dispositivo.estado, dispositivo.idUsuario))
            conn.commit()
            return cursor.lastrowid
        except mysql.connector.Error as err:
            print(f"Error al crear dispositivo: {err}")
            return -1
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()

    def get_device(self, id_dispositivo: int):
        try:
            conn = self._db.conectar()
            cursor = conn.cursor()
            query = """SELECT id_dispositivo, nombre, tipo, marca, estado, id_usuario
                       FROM Dispositivo WHERE id_dispositivo = %s"""
            cursor.execute(query, (id_dispositivo,))
            row = cursor.fetchone()
            if row:
                return Dispositivo(row[0], row[1], row[2], row[3], row[4], row[5], [])
            return None
        except mysql.connector.Error as err:
            print(f"Error al obtener dispositivo: {err}")
            return None
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()

    def get_all(self):
        try:
            conn = self._db.conectar()
            cursor = conn.cursor()
            cursor.execute("SELECT id_dispositivo, nombre, tipo, marca, estado, id_usuario FROM Dispositivo")
            rows = cursor.fetchall()
            dispositivos = [Dispositivo(r[0], r[1], r[2], r[3], r[4], r[5], []) for r in rows]
            return dispositivos
        except mysql.connector.Error as err:
            print(f"Error al listar dispositivos: {err}")
            return []
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()

    def update(self, dispositivo: Dispositivo):
        try:
            conn = self._db.conectar()
            cursor = conn.cursor()
            query = """UPDATE Dispositivo
                       SET nombre=%s, tipo=%s, marca=%s, estado=%s, id_usuario=%s
                       WHERE id_dispositivo=%s"""
            cursor.execute(query, (dispositivo.nombre, dispositivo.tipo, dispositivo.marca,
                                   dispositivo.estado, dispositivo.idUsuario, dispositivo.id))
            conn.commit()
        except mysql.connector.Error as err:
            print(f"Error al actualizar dispositivo: {err}")
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()

    def delete_device(self, id_dispositivo: int):
        try:
            conn = self._db.conectar()
            cursor = conn.cursor()
            query = "DELETE FROM Dispositivo WHERE id_dispositivo=%s"
            cursor.execute(query, (id_dispositivo,))
            conn.commit()
        except mysql.connector.Error as err:
            print(f"Error al eliminar dispositivo: {err}")
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()
