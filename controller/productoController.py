# Archivo controlador de los productos

# Importaciones
from model.productoModel import Producto


class ProductoController:

    @staticmethod
    def convertir_a_numero(valor, tipo, mensaje):
        """Funcion que convierte un valor del formulario a int o float"""
        try:
            texto = str(valor).strip().replace(",", ".")  # Permite "1200,50"
            return tipo(texto)
        except ValueError:
            raise ValueError(mensaje)

    def validar(self, nombre, categoria, valor_costo, valor_venta, stock, stock_minimo):
        """
        Funcion que valida los datos y devuelve:
        (nombre, categoria, valor_costo, valor_venta, stock, stock_minimo).

        Devuelve ValueError si algún dato no es válido.
        """
        nombre = str(nombre).strip()
        if not nombre:
            raise ValueError("El nombre es obligatorio")

        categoria = str(categoria).strip()
        if not categoria:
            raise ValueError("La categoría es obligatoria")

        valor_costo = self.convertir_a_numero(
            valor_costo, float, "El costo debe ser un número"
        )
        
        valor_venta = self.convertir_a_numero(
            valor_venta, float, "El valor de venta debe ser un número"
        )
        if valor_costo <= 0 or valor_venta <= 0:
            raise ValueError("El costo y el valor de venta deben ser mayores a 0")

        stock = self.convertir_a_numero(
            stock, int, "El stock debe ser un número entero"
        )
        stock_minimo = self.convertir_a_numero(
            stock_minimo, int, "El stock mínimo debe ser un número entero"
        )
        if stock < 0 or stock_minimo < 0:
            raise ValueError("El stock no puede ser negativo")

        return nombre, categoria, valor_costo, valor_venta, stock, stock_minimo

    def crear_producto(self, nombre, categoria, valor_costo, valor_venta, stock, stock_minimo):
        """Funcion que crea el producto en la base de datos si la validacion fue correcta"""
        
        datos = self.validar(
            nombre, categoria, valor_costo, valor_venta, stock, stock_minimo
        )
        producto = Producto(*datos)
        return producto.crear_producto()
    
    def traer_stock_bajo(self):
        """Funcion que pasa a la vista los productos con stock bajo."""
        return Producto.listar_stock_bajo()

    def editar_producto(self, id, nombre, categoria, valor_costo, valor_venta, stock, stock_minimo):
        """Funcion que edita el producto de la base de datos si la validacion fue correcta"""

        datos = self.validar(
            nombre, categoria, valor_costo, valor_venta, stock, stock_minimo
        )
        producto = Producto(*datos)
        return producto.editar_producto(id)

    def traer_productos(self):
        """Funcion que obtiene todos los productos y los pasa a la vista."""
        return Producto.listar_producto()

    def traer_producto(self, id):
        """Funcion que obtiene un producto por su identificador y lo pasa a la vista."""
        return Producto.obtener_producto(id)

    def eliminar_producto(self, id):
        """Funcion que elimina un producto de la base de datos por su identificador."""
        return Producto.eliminar_producto(id)
