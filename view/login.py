# Archivo vista del login

# importaciones
import customtkinter as ctk 
from tkinter import messagebox
from PIL import Image
import os 

# os.path.dirname recibe una ruta y devuelve la carpeta que la contiene
RUTA = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) # RUTA =  proyecto_mvc_2/View/
# __file__: ruta relativa puede variar

class Login:
    def __init__(self):
        self.ventana = ctk.CTk()
        self.ventana.title("Central de Bebidas - Login")
        self.ventana.geometry("400x450")
        self.ventana.resizable(False,False)
        print("--- VENTANA LOGIN ---")
        
        # Titulo
        self.lbl_titulo = ctk.CTkLabel(
            self.ventana,
            text="Central de Bebidas - Login",
            font=ctk.CTkFont(size=24,weight="bold")
        )
        self.lbl_titulo.pack(pady=(50,5))
        
        # Logo
        self.logo = ctk.CTkImage(
            # Carga la imagen con pillow y arma la ruta con la devuelta anteriormente y la imagen. 
            light_image=Image.open(os.path.join(RUTA,"assets","icono.png")),
            # Tamaño de la imagen
            size=(100,100)
        )
        self.lbl_logo = ctk.CTkLabel(
            self.ventana,
            image=self.logo,
            text=""
            )
        self.lbl_logo.pack(pady=(30,30))
        
        # Campo de usuario
        self.entry_usuario = ctk.CTkEntry(
            self.ventana,
            placeholder_text="Usuario",
            width=250
        )
        self.entry_usuario.pack(pady=10)
        
        # Campo Contraseña
        self.entry_contrasenia = ctk.CTkEntry(
            self.ventana,
            placeholder_text="Contraseña",
            width=250,
            show="*"
        )
        self.entry_contrasenia.pack(pady=10)
        
        # Boton
        self.btn_ingresar = ctk.CTkButton(
            self.ventana,
            text="Ingresar",
            width=100,
            fg_color="#2E86DE",
            hover_color="#1B4F8A",
            text_color="white",
            
        )
        self.btn_ingresar.pack(pady=20)
        
    # Funciones
    def iniciar_ventana(self):
    # Inicia el bucle principal de la ventana de inicio de sesión.
        self.ventana.mainloop()

    def cerrar_ventana(self):
    # Cierra y destruye la ventana de inicio de sesión.
        self.ventana.destroy()

    def obtener_usuario(self):
    # Obtiene el texto ingresado en el campo de usuario y elimina los espacios laterales.
        usuario = self.entry_usuario.get().strip()
        return usuario

    def obtener_contrasenia(self):
    # Obtiene el texto ingresado en el campo de contraseña y elimina los espacios laterales.
        contrasenia = self.entry_contrasenia.get().strip()
        return contrasenia

    def mostrar_error(self,mensaje):
    # Muestra una ventana emergente con el mensaje de error recibido.
        messagebox.showerror("Error",mensaje)

    def mostrar_exito(self,mensaje):
    # Muestra una ventana emergente con el mensaje de exito recibido.
        messagebox.showinfo("Exito",mensaje)

    def set_comando(self,funcion):
    # Asigna la función que se ejecutará al presionar el botón de ingresar.
        self.btn_ingresar.configure(command=funcion)
