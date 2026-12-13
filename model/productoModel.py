# Archivo modelo de producto

# Importaciones
import sqlite3 
from DB.database import Conexion

class Producto:
    def __init__(self, nombre, categoria, valor_costo, valor_venta, stock, stock_minimo):
        self.nombre = nombre
        self.categoria = categoria
        self.valor_costo = valor_costo
        self.valor_venta = valor_venta
        self.stock = stock
        self.stock_minimo = stock_minimo

    def hay_error(self,e):
        """Traduce un sqlite3.IntegrityError a un ValueError con mensaje claro."""
        mensaje = str(e)
        print(mensaje)
        
        if "UNIQUE" in mensaje:
            return ValueError("Ya existe un producto con ese nombre")
        if "NOT NULL" in mensaje:
            return ValueError("Hay campos obligatorios sin completar")
        if "CHECK" in mensaje:
            return ValueError("El costo y el valor de venta deben ser mayores a 0")
        
        return ValueError("Los datos no cumplen las restricciones de la base de datos")   

    @staticmethod
    def listar_stock_bajo():
        """Devuelve los productos cuyo stock llegó al mínimo o está por debajo."""
        """Devuelve tuplas (id, nombre, stock, stock_minimo), de menor a mayor stock."""
        conn = None
        try:
            conn = Conexion.abrir_conexion()
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT id, nombre, stock, stock_minimo
                FROM productos
                WHERE stock <= stock_minimo
                ORDER BY stock
                """
            )
            return cursor.fetchall()

        except sqlite3.Error as e:
            print(f"Error al listar stock bajo: {e}")
            return []

        finally:
            if conn:
                conn.close()

    def crear_producto(self):
        """Crea un producto nuevo en la base de datos y evita duplicar nombres existentes"""
        """Lanza ValueError si el nombre ya existe"""
        conn = None 
        try:
            conn = Conexion.abrir_conexion()
            cursor = conn.cursor()
            
            # 1. Busca si ya existe el producto 
            cursor.execute(
                "SELECT nombre FROM productos WHERE nombre = ?",
                (self.nombre,),
            )
            if cursor.fetchone() is not None:
                raise ValueError("Ya existe un producto con ese nombre")
            
            # 2. Lo inserta
            cursor.execute("INSERT INTO productos (nombre, categoria, valor_costo, valor_venta, stock, stock_minimo) VALUES (?,?,?,?,?,?)",(self.nombre,self.categoria,self.valor_costo,self.valor_venta,self.stock,self.stock_minimo))
            conn.commit()
            return True
        
        except sqlite3.IntegrityError as e:
            raise self.hay_error(e)
        
        except sqlite3.Error as e:
            print(f"Error al crear producto: {e}")
            return False
        
        finally:
            if conn:
                conn.close()

    @staticmethod
    def listar_producto():
        """Devuelve una lista de tuplas (id, nombre, categoria, valor_costo, valor_venta, stock, stock_minimo)."""
        conn = None
        try:
            conn = Conexion.abrir_conexion()
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, nombre, categoria, valor_costo, valor_venta, stock, stock_minimo FROM productos ORDER BY nombre"
            )
            return cursor.fetchall()
        
        except sqlite3.Error as e:
            print(f"Error al listar productos: {e}")
            return []
        
        finally:
            if conn:
                conn.close()

    @staticmethod
    def obtener_producto(id):
        """Devuelve (id, nombre, categoria, valor_costo, valor_venta, stock, stock_minimo) o None."""
        conn = None
        try:
            conn = Conexion.abrir_conexion()
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, nombre, categoria, valor_costo, valor_venta, stock, stock_minimo FROM productos WHERE id = ?",
                (id,)
            )
            return cursor.fetchone()

        except sqlite3.Error as e:
            print(f"Error al obtener producto con id {id}: {e}")
            return None

        finally:
            if conn:
                conn.close()

    def editar_producto(self, id):
        """Actualiza el producto en la base de datos con el id dado. Lanza ValueError si los datos no cumplen las restricciones."""
        conn = None
        try:
            conn = Conexion.abrir_conexion()
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE productos SET nombre = ?, categoria = ?, valor_costo = ?, valor_venta = ?, stock = ?, stock_minimo = ? WHERE id = ?",
                (self.nombre, self.categoria, self.valor_costo, self.valor_venta, self.stock, self.stock_minimo, id),
            )
            conn.commit()
            return True

        except sqlite3.IntegrityError as e:
            raise self.hay_error(e)

        except sqlite3.Error as e:
            print(f"Error al editar producto con id {id}: {e}")
            return False

        finally:
            if conn:
                conn.close()

    def descontar_stock(self,id,cantidad):
        """ Descuenta el stock en la base de datos. Lanza ValueError si no existe stock"""
        
        conn = None 
        try:
            conn = Conexion.abrir_conexion()
            cursor = conn.cursor()
            cursor.execute("SELECT stock FROM productos WHERE id = ?",(id,))
            stock = cursor.fetchone()
            
            if stock is None or stock[0] < cantidad:
                raise ValueError(f"Sin stock suficiente: {id}")
            
            cursor.execute("UPDATE productos SET stock = stock - ? WHERE id = ? AND stock >= ?",(cantidad,id,cantidad))
            self.stock -= cantidad
            
        except sqlite3.Error as e:
            print(f"Error al descontar el stock: {e}")
            
        finally:
            if conn:
                conn.close()

    @staticmethod
    def eliminar_producto(id):
        """Elimina el producto de la base de datos con el identificador."""
        conn = None
        try:
            conn = Conexion.abrir_conexion()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM productos WHERE id = ?", (id,))
            conn.commit()
            return True

        except sqlite3.Error as e:
            print(f"Error al eliminar producto con id {id}: {e}")
            return False

        finally:
            if conn:
                conn.close()