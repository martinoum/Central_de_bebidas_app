# Archivo vista del formulario de usuarios

# Importaciones
import customtkinter as ctk
from controller.usuarioController import UsuarioController
from tkinter import messagebox

class FormularioUsuario:
    def __init__(self, ventana, actualizar_tabla, usuario=None):
        """Inicializa el formulario y define si se crearán o editarán datos."""

        self.ventana = ventana
        self.actualizar_tabla = actualizar_tabla
        self.controlador = UsuarioController()
        self.usuario = usuario

        # Determina el modo y el título del formulario
        if self.usuario:
            self.modo = "editar"
            self.titulo = "Editar Usuario"
        else:
            self.modo = "crear"
            self.titulo = "Crear Usuario"

        roles = ["Administrador", "Vendedor","Repositor"]
        
        # Card
        self.card = ctk.CTkToplevel(master=self.ventana)
        self.card.title("Formulario")
        self.card.geometry("400x500")
        self.card.resizable(False,False)
        
        # Grid
        self.card.grid_columnconfigure(0,weight=1)
        self.card.grid_columnconfigure(1,weight=1)
        
        # Titulo
        self.lbl_titulo = ctk.CTkLabel(
            self.card,
            text=self.titulo,
            font=("Roboto", 18, "bold"),
            text_color="white"
        )
        self.lbl_titulo.grid(
            row=0, column=0, columnspan=2,
            sticky="w",
            padx=20, pady=(20, 25)
        )
        
        # Entry usuario
        self.lbl_usuario = ctk.CTkLabel(
            self.card,
            text="Nombre del usuario",
            text_color="#9e9e9e",
            font=("Roboto", 12)
        )
        self.lbl_usuario.grid(
            row=1, column=0, columnspan=2,
            sticky="w",
            padx=20, pady=(0, 5)
        )

        self.entry_usuario = ctk.CTkEntry(
            self.card,
            placeholder_text="IgnacioCeballe",
            fg_color="#1e1e1e",
            border_color="#383838",
            height=38
        )
        self.entry_usuario.grid(
            row=2, column=0, columnspan=2,
            sticky="ew",
            padx=20, pady=(0, 15)
        )
        
        # Entry contraseña
        self.lbl_contrasenia = ctk.CTkLabel(
            self.card,
            text="Contraseña",
            text_color="#9e9e9e",
            font=("Roboto", 12)
        )
        self.lbl_contrasenia.grid(
            row=3, column=0, columnspan=2,
            sticky="w",
            padx=20, pady=(0, 5)
        )

        self.entry_contrasenia = ctk.CTkEntry(
            self.card,
            placeholder_text="********",
            show="*",
            fg_color="#1e1e1e",
            border_color="#383838",
            height=38
        )
        self.entry_contrasenia.grid(
            row=4, column=0, columnspan=2,
            sticky="ew",
            padx=20, pady=(0, 15)
        )

        # Entry rol
        self.lbl_rol = ctk.CTkLabel(
            self.card,
            text="Rol",
            text_color="#9e9e9e",
            font=("Roboto", 12)
        )
        self.lbl_rol.grid(
            row=5, column=0, columnspan=2,
            sticky="w",
            padx=20, pady=(0, 5)
        )

        self.entry_rol = ctk.CTkOptionMenu(
            self.card,
            values=roles,
            fg_color="#1e1e1e",
            button_color="#383838",
            button_hover_color="#505050",
            dropdown_fg_color="#1e1e1e",
            dropdown_hover_color="#383838",
            height=38
        )
        self.entry_rol.set("Vendedor")
        self.entry_rol.grid(
            row=6, column=0, columnspan=2,
            sticky="ew",
            padx=20, pady=(0, 15)
        )

        # Botones
        self.btn_cancelar = ctk.CTkButton(
            self.card,
            text="Cancelar",
            fg_color="transparent",
            border_width=1,
            border_color="#444444",
            hover_color="#333333",
            height=40,
            command=self.card.destroy
        )
        self.btn_cancelar.grid(
            row=7, column=0,
            sticky="ew",
            padx=(20, 5), pady=(15, 20)
        )

        self.btn_guardar = ctk.CTkButton(
            self.card,
            text="✓  Guardar",
            fg_color="#1e9e75",
            hover_color="#18805e",
            height=40,
            text_color="white",
            command=self.guardar_usuario
        )
        self.btn_guardar.grid(
            row=7, column=1,
            sticky="ew",
            padx=(5, 20), pady=(15, 20)
        )
        
        if self.usuario is not None:
            self.cargar_datos()
            
    # ---- Funciones del formulario ----
    
    def cargar_datos(self):
        """Carga en el formulario los datos del usuario que se está editando."""
        
        self.entry_usuario.insert("end",self.usuario[1])
        self.entry_contrasenia.insert("end",self.usuario[2])
        self.entry_rol.set(self.usuario[3])
        

    def guardar_usuario(self):
        """Guarda los datos del formulario creando o editando un usuario."""

        usuario = self.entry_usuario.get().strip()
        contrasenia = self.entry_contrasenia.get().strip()
        rol = self.entry_rol.get()

        try:
            if self.modo == "editar":
                validado = self.controlador.editar_usuario(self.usuario[0], usuario, contrasenia, rol)
                mensaje = "Usuario editado"
            else:
                validado = self.controlador.crear_usuario(usuario, contrasenia, rol)
                mensaje = "Usuario creado"
        except ValueError as e:
            messagebox.showwarning("Datos inválidos", str(e), parent=self.card)
            return

        if validado:
            messagebox.showinfo("Éxito", mensaje, parent=self.card)
            self.actualizar_tabla()
            self.card.destroy()
        else:
            messagebox.showerror("Error", "No se pudo guardar el usuario", parent=self.card)