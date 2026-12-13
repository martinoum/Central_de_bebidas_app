# Ventana principal de la aplicacion

# Importaciones
import customtkinter as ctk 

# Importacion de vistas
from view.barra import Barra
from view.productos import VentanaProducto
from view.usuario import VentanaUsuario
from view.ventas import VentanaVenta
from view.registro_ventas import VentanaRegistro

class VentanaPrincipal():
    
    # Constructor 
    def __init__(self,rol):
        # Atributos
        self.ventana = ctk.CTk()
        self.ventana.geometry("1000x700")
        self.ventana.title("Central de Bebidas")
        self.ventana.resizable(False,False)
        self.rol = rol 
        print("--- VENTANA PRINCIPAL ---")
        
        # Modulo 1: Barra de navegacion
        barra = Barra(self.ventana,self.rol,self.mostrar_seccion)
        
        # Contenedor donde se muestran los modulos
        self.contenedor = ctk.CTkFrame(self.ventana)
        self.contenedor.pack(side="top",fill="both",expand=True)
        
        # Modulo 2: productos
        frame_productos = ctk.CTkFrame(self.contenedor)
        self.vista_productos = VentanaProducto(frame_productos,self.rol)
        
        # Modulo 3: usuarios
        frame_usuarios = ctk.CTkFrame(self.contenedor)
        self.vista_usuarios = VentanaUsuario(frame_usuarios)
        
        # Modulo 4: ventas
        frame_ventas = ctk.CTkFrame(self.contenedor)
        self.vista_ventas = VentanaVenta(frame_ventas)
        
        # Modulo 5: Historial de ventas
        frame_registro_ventas = ctk.CTkFrame(self.contenedor)
        self.vista_registro_ventas = VentanaRegistro(frame_registro_ventas)
        
        # Registros de secciones
        self.frames = {
            "usuarios" : frame_usuarios,
            "productos" : frame_productos,
            "ventas" : frame_ventas,
            "registro_ventas" : frame_registro_ventas
        }

    def mostrar_seccion(self,seccion):
        # Cambia de sección: oculta todos los marcos registrados y muestra el seleccionado
        # Oculta los frames
        for frame in self.frames.values(): 
            frame.pack_forget()
            
        if seccion == "productos":
            self.vista_productos.cargar_datos()
        elif seccion == "usuarios":
            self.vista_usuarios.cargar_datos()
        
        self.frames[seccion].pack(fill="both",expand=True)
        
    def iniciar_ventana(self):
        # Inicia el bucle principal de la ventana para mostrarla y atender sus eventos
        self.ventana.mainloop()
