# Archivo de la barra de barraegacion

# Importaciones
import customtkinter as ctk 

class Barra:
    
    def __init__(self,ventana,rol,mostrar_seccion):
    # Constructor
        self.barra = ctk.CTkFrame(ventana,height=60,corner_radius=0)
        self.barra.pack(side="top",fill="x")
        self.barra.pack_propagate(False)
        
        self.btn_usuarios = ctk.CTkButton(
            self.barra, text="Usuarios",
            command=lambda: mostrar_seccion("usuarios"))
        
        self.btn_productos = ctk.CTkButton(
            self.barra, text="Productos",
            command=lambda: mostrar_seccion("productos"))
        
        self.btn_ventas = ctk.CTkButton(
            self.barra, text="Ventas",
            command=lambda: mostrar_seccion("ventas"))
        
        self.btn_registro_ventas = ctk.CTkButton(
            self.barra, text="Historial de Ventas",
            command=lambda: mostrar_seccion("registro_ventas"))
        
        if rol == "Administrador":
            self.btn_usuarios.pack(side="left", padx=(15, 5), pady=10)
            self.btn_productos.pack(side="left", padx=5, pady=10)
            self.btn_ventas.pack(side="left", padx=5, pady=10)
            self.btn_registro_ventas.pack(side="left", padx=5, pady=10)

        
        if rol == "Repositor":
            self.btn_productos.pack(side="left", padx=5, pady=10)
        
        if rol == "Vendedor":
            self.btn_productos.pack(side="left", padx=5, pady=10)
            self.btn_ventas.pack(side="left", padx=5, pady=10)
            self.btn_registro_ventas.pack(side="left", padx=5, pady=10)
            

