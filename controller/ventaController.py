# Archivo controlador de ventas

# Importaciones
from model.productoModel import Producto
from model.ventaModel import Ventas
from pathlib import Path

class VentaController:
    
    def __init__(self):
        """Inicializa una lista vacía que representa los productos del carrito"""
        
        self.carrito = []

    def agregar_producto(self, id_producto, cantidad_pedida):
        """Agrega un producto al carrito o suma unidades si ya fue agregado."""
        
        if cantidad_pedida <= 0:
            raise ValueError("La cantidad pedida debe ser mayor a cero")

        producto = Producto.obtener_producto(id_producto)
        
        if producto is None:
            raise ValueError("Producto no encontrado")

        for item in self.carrito:
            if item["id_producto"] == id_producto:
                nueva_cantidad = item["cantidad"] + cantidad_pedida
                
                if nueva_cantidad > producto[5]:
                    raise ValueError("Stock insuficiente")
                
                item["cantidad"] = nueva_cantidad
                item["subtotal"] = producto[4] * nueva_cantidad
                break
        else:
            if cantidad_pedida > producto[5]:
                raise ValueError("Stock insuficiente")
            
            self.carrito.append({
                "id_producto": producto[0],
                "nombre": producto[1],
                "precio": producto[4],
                "cantidad": cantidad_pedida,
                "subtotal": producto[4] * cantidad_pedida,
            })

    def quitar_producto(self, id_producto, cantidad_quitar):
        """Reduce la cantidad de un producto o lo elimina si se retiran todas sus unidades"""
        
        if cantidad_quitar <= 0:
            raise ValueError("La cantidad es inválida")
        
        for item in self.carrito:
            if item["id_producto"] == id_producto:
                if cantidad_quitar > item["cantidad"]:
                    raise ValueError("La cantidad es mayor a la existente en el carrito")
                
                elif cantidad_quitar == item["cantidad"]:
                    self.carrito.remove(item)
                    
                else:
                    item["cantidad"] -= cantidad_quitar
                    item["subtotal"] = item["precio"] * item["cantidad"]
                break
        else:
            raise ValueError("Ese producto no está en el carrito")

    def calcular_total(self):
        """Suma los subtotales de todos los productos y devuelve el total del carrito"""
        total= 0
        
        for item in self.carrito:
            total = item["subtotal"] + total
        
        return total

    def vaciar_carrito(self):
        """Elimina todos los productos almacenados en el carrito"""
        self.carrito.clear()

    def confirmar_venta(self):
        """Registra la venta y guarda el ticket en un archivo. Devuelve True o False."""

        if not self.carrito:
            raise ValueError("El carrito está vacío")

        total = self.calcular_total()
        items = list(self.carrito)  # copia, porque después se vacía

        id_venta = Ventas.registrar_ventas(self.carrito, total)
        if not id_venta:
            return False

        self.vaciar_carrito()

        # Armar el ticket
        texto = "CENTRAL DE BEBIDAS\n"
        texto += "-" * 30 + "\n"
        texto += f"Ticket #{id_venta}\n"
        texto += "-" * 30 + "\n"
        for item in items:
            texto += f"{item['nombre']}\n"
            texto += f"{item['cantidad']} x ${item['precio']:.2f} = ${item['subtotal']:.2f}\n"
        texto += "-" * 30 + "\n"
        texto += f"TOTAL: ${total:.2f}\n"
        texto += "Gracias por su compra!\n"

        # Guardar una copia vigente y archivar el ticket por número de venta
        directorio_app = Path(__file__).resolve().parent.parent
        ruta_ticket = directorio_app / "ticket.txt"
        ruta_tickets = directorio_app / "tickets"
        ruta_tickets.mkdir(parents=True, exist_ok=True)
        ruta_archivada = ruta_tickets / f"ticket_{id_venta}.txt"

        ruta_ticket.write_text(texto, encoding="utf-8")
        ruta_archivada.write_text(texto, encoding="utf-8")

        return True
    
    def traer_ventas(self):
        """Solicita al modelo el listado de todas las ventas.Pasa todas las ventas a la vista."""
        return Ventas.listar_ventas()

    def traer_detalle(self, id_venta):
        """Solicita al modelo el detalle correspondiente a una venta. Pasa el detalle de una venta a la vista."""
        return Ventas.obtener_detalle(id_venta)
