# DB/database.py

import sqlite3
from pathlib import Path


class Conexion:

    # Carpeta permanente de datos del usuario
    CARPETA_DATOS = (
        Path.home() /
        ".local" /
        "share" /
        "CentralDeBebidas"
    )

    # Creamos la carpeta si no existe
    CARPETA_DATOS.mkdir(parents=True, exist_ok=True)

    # Ruta absoluta de la base de datos
    RUTA_DB = CARPETA_DATOS / "central_bebidas.db"

    @classmethod
    def abrir_conexion(cls):
        try:
            conn = sqlite3.connect(cls.RUTA_DB)
            return conn

        except sqlite3.Error as e:
            print(f"Error al abrir la conexión: {e}")
            return None

    @staticmethod
    def crear_tablas():
        conn = None

        try:
            conn = Conexion.abrir_conexion()

            if conn is not None:
                cursor = conn.cursor()

                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS productos (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nombre TEXT NOT NULL UNIQUE,
                        categoria TEXT NOT NULL,
                        valor_costo REAL NOT NULL CHECK (valor_costo > 0),
                        valor_venta REAL NOT NULL CHECK (valor_venta > 0),
                        stock INTEGER NOT NULL DEFAULT 0,
                        stock_minimo INTEGER NOT NULL DEFAULT 0
                    );
                """)

                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS usuarios (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        usuario TEXT NOT NULL UNIQUE,
                        contrasenia TEXT NOT NULL,
                        rol TEXT NOT NULL
                    );
                """)

                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS ventas (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        fecha TEXT NOT NULL,
                        total REAL NOT NULL
                    );
                """)

                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS detalle_venta (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        id_venta INTEGER NOT NULL,
                        id_producto INTEGER NOT NULL,
                        cantidad INTEGER NOT NULL CHECK (cantidad > 0),
                        precio_unitario REAL NOT NULL,
                        subtotal REAL NOT NULL,
                        FOREIGN KEY (id_venta) REFERENCES ventas(id),
                        FOREIGN KEY (id_producto) REFERENCES productos(id)
                    );
                """)

                conn.commit()
                print("Tablas creadas correctamente.")

        except sqlite3.Error as e:
            print(f"Error al crear tablas: {e}")

        finally:
            if conn:
                conn.close()