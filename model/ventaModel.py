import datetime
import sqlite3

from DB.database import Conexion


class Ventas:
    
    @staticmethod
    def registrar_ventas(carrito, total):
        """Registra una venta validada y sus productos, inserta el detalle y reduce el stock en una transacción de base de datos, devolviendo True si todo se confirma o False ante una conexión fallida o datos iniciales inválidos"""
    
        conn = None

        try:
            if not carrito:
                print("El carrito esta vacio.")
                return None

            if total <= 0:
                print("El total de la venta debe ser mayor a cero.")
                return None

            conn = Conexion.abrir_conexion()
            if conn is None:
                return None 

            cursor = conn.cursor()
            cursor.execute("PRAGMA foreign_keys = ON")

            fecha = datetime.datetime.now().strftime("%d-%m-%Y  %H:%M")
            cursor.execute(
                """
                INSERT INTO ventas (fecha, total)
                VALUES (?, ?)
                """,
                (fecha, total),
            )

            id_venta = cursor.lastrowid
            suma_subtotales = 0

            for item in carrito:
                id_producto = item["id_producto"]
                cantidad = item["cantidad"]
                precio = item["precio"]
                subtotal = item["subtotal"]

                if cantidad <= 0:
                    raise ValueError("La cantidad debe ser mayor a cero")

                if precio <= 0:
                    raise ValueError("El precio debe ser mayor a cero")

                if subtotal <= 0:
                    raise ValueError("El subtotal debe ser mayor a cero")

                if subtotal != precio * cantidad:
                    raise ValueError(
                        "El subtotal no coincide con el precio y la cantidad"
                    )

                suma_subtotales += subtotal

                cursor.execute(
                    """
                    INSERT INTO detalle_venta
                        (id_venta, id_producto, cantidad, precio_unitario, subtotal)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (id_venta, id_producto, cantidad, precio, subtotal),
                )

                cursor.execute(
                    """
                    UPDATE productos
                    SET stock = stock - ?
                    WHERE id = ? AND stock >= ?
                    """,
                    (cantidad, id_producto, cantidad),
                )

                if cursor.rowcount == 0:
                    raise ValueError("Stock insuficiente")

            if suma_subtotales != total:
                raise ValueError(
                    "El total no coincide con la suma de los subtotales"
                )

            conn.commit()
            return id_venta # para imprimir el ticket

        except (sqlite3.Error, ValueError) as error:
            print(f"Error al registrar la venta: {error}")
            if conn:
                conn.rollback()
            return None 

        finally:
            if conn:
                conn.close()
                
    @staticmethod
    def listar_ventas():
        """Devuelve una lista de tuplas (id, fecha, total) con las ventas."""
        conn = None
        try:
            conn = Conexion.abrir_conexion()
            cursor = conn.cursor()
            cursor.execute("SELECT id, fecha, total FROM ventas ORDER BY id DESC")
            return cursor.fetchall()

        except sqlite3.Error as e:
            print(f"Error al listar ventas: {e}")
            return []

        finally:
            if conn:
                conn.close()

    @staticmethod
    def obtener_detalle(id_venta):
        """Devuelve los productos vendidos en una venta. Devuelve tuplas (id_producto, nombre, cantidad, precio_unitario, subtotal) con el detalle de venta."""
        conn = None
        try:
            conn = Conexion.abrir_conexion()
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT d.id_producto, p.nombre, d.cantidad, d.precio_unitario, d.subtotal
                FROM detalle_venta d
                LEFT JOIN productos p ON p.id = d.id_producto
                WHERE d.id_venta = ?
                """,
                (id_venta,),
            )
            return cursor.fetchall()

        except sqlite3.Error as e:
            print(f"Error al obtener detalle de la venta {id_venta}: {e}")
            return []

        finally:
            if conn:
                conn.close()
                
    @staticmethod
    def obtener_venta(id_venta):
        """Devuelve (id,fecha,total) de una venta o None si no existe"""
        conn = None 
        try:
            conn = Conexion.abrir_conexion()
            cursor = conn.cursor()
            cursor.execute("SELECT id,fecha,total FROM ventas WHERE id = ?",(id_venta,))
            return cursor.fetchone()
        except sqlite3.Error as e: 
            print(f"Error al obtener la venta {id_venta} : {e}")
            return None 
        finally:
            if conn:
                conn.close()



