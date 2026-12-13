# Archivo modelo de Usuario

# importaciones
import sqlite3 
from DB.database import Conexion


class Usuario:

    def __init__(self, usuario, contrasenia, rol):
        self.usuario = usuario
        self.contrasenia = contrasenia
        self.rol = rol

    def crear_usuario(self):
        """Guarda un usuario nuevo en la base de datos y evita duplicar nombres existentes. Inserta el usuario. Lanza ValueError si el nombre ya existe."""
        
        conn = None
        try:
            conn = Conexion.abrir_conexion()
            cursor = conn.cursor()

            # 1. Busca si ya existe el usuario
            cursor.execute(
                "SELECT usuario FROM usuarios WHERE usuario = ?",
                (self.usuario,),
            )
            if cursor.fetchone() is not None:
                raise ValueError("Ya existe un usuario con ese nombre")

            # 2. Lo inserta
            cursor.execute(
                "INSERT INTO usuarios (usuario, contrasenia, rol) VALUES (?, ?, ?)",
                (self.usuario, self.contrasenia, self.rol),
            )
            conn.commit()
            return True

        except sqlite3.IntegrityError:
            raise ValueError("Ya existe un usuario con ese nombre")

        except sqlite3.Error as e:
            print(f"Error al crear usuario: {e}")
            return False

        finally:
            if conn:
                conn.close()

    @staticmethod
    def listar_usuario():
        """Devuelve una lista de tuplas (id, usuario, contrasenia, rol) con los usuarios a la vista."""
        conn = None
        try:
            conn = Conexion.abrir_conexion()
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, usuario, contrasenia, rol FROM usuarios ORDER BY id"
            )
            return cursor.fetchall()

        except sqlite3.Error as e:
            print(f"Error al listar usuarios: {e}")
            return []

        finally:
            if conn:
                conn.close()

    @staticmethod
    def obtener_usuario(id):
        """Busca y devuelve los datos del usuario con el identificador indicado.Devuelve (id, usuario, contrasenia, rol) o None."""
        conn = None
        try:
            conn = Conexion.abrir_conexion()
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, usuario, contrasenia, rol FROM usuarios WHERE id = ?",
                (id,),
            )
            return cursor.fetchone()

        except sqlite3.Error as e:
            print(f"Error al obtener usuario con id {id}: {e}")
            return None

        finally:
            if conn:
                conn.close()

    @staticmethod
    def obtener_rol(usuario, contrasenia):
        """Busca en la base de datos y devuelve el rol si las credenciales son correctas, o None."""
        conn = None
        try:
            conn = Conexion.abrir_conexion()
            cursor = conn.cursor()
            cursor.execute(
                "SELECT rol FROM usuarios WHERE usuario = ? AND contrasenia = ?",
                (usuario, contrasenia),
            )
            resultado = cursor.fetchone()  # (rol,) o None
            return resultado[0] if resultado else None

        except sqlite3.Error as e:
            print(f"Error al obtener rol: {e}")
            return None

        finally:
            if conn:
                conn.close()

    def editar_usuario(self, id):
        """Actualiza el usuario con el identificador. Lanza ValueError si el nombre ya existe."""
        conn = None
        try:
            conn = Conexion.abrir_conexion()
            cursor = conn.cursor()
            
            cursor.execute("SELECT usuario FROM usuarios WHERE id = ?",(id,))
            usuario = cursor.fetchone()
            
            if usuario[0] == "admin":
                raise ValueError("No puedes editar el usuario admin.")
            
            else:
                cursor.execute(
                    "UPDATE usuarios SET usuario = ?, contrasenia = ?, rol = ? WHERE id = ?",
                    (self.usuario, self.contrasenia, self.rol, id),
                )
            conn.commit()
            return True

        except sqlite3.IntegrityError:
            raise ValueError("Ya existe un usuario con ese nombre")

        except sqlite3.Error as e:
            print(f"Error al editar usuario con id {id}: {e}")
            return False

        finally:
            if conn:
                conn.close()

    @staticmethod
    def eliminar_usuario(id):
        """Elimina el usuario de la base de datos con el identificador"""
        conn = None
        try:
            conn = Conexion.abrir_conexion()
            cursor = conn.cursor()
            
            cursor.execute("SELECT usuario FROM usuarios WHERE id = ?",(id,))
            usuario = cursor.fetchone()
                        
            if usuario[0] == "admin":
                raise ValueError("No puedes eliminar el usuario admin.")
            else:
                cursor.execute("DELETE FROM usuarios WHERE id = ?", (id,))
            
            conn.commit()
            return True

        except sqlite3.Error as e:
            print(f"Error al eliminar usuario con id {id}: {e}")
            return False

        finally:
            if conn:
                conn.close()
