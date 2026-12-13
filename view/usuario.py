# Archivo de la vista de usuarios

# Importaciones
import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox
from controller.usuarioController import UsuarioController
from view.formularioUsuario import FormularioUsuario

# Constantes
ENCABEZADOS = ["ID", "Usuario", "Contraseña", "Rol"]
ANCHO_COLUMNAS = {"ID": 70}  
ANCHO_COLUMNA_DEFECTO = 100

COLOR_BOTON = "#2e2e2c"
COLOR_HOVER_OK = "#1e9e75"
COLOR_HOVER_PELIGRO = "#9e241e"


class VentanaUsuario:
    def __init__(self, ventana):

        # ---- Propiedades ----
        self.ventana = ventana
        self.controlador = UsuarioController()
        self.usuario_seleccionado = None
        self.usuarios = []

        self.frame = ctk.CTkFrame(
            self.ventana,
            fg_color="transparent",
            border_width=1,
            border_color="#333333",
            height=80,
        )
        self.frame.pack(fill="both", padx=10, pady=10)

        # La columna 0 (labels) se estira; las de los botones no
        self.frame.grid_columnconfigure(0, weight=1)

        # Labels
        self.lbl_usuario = ctk.CTkLabel(
            self.frame,
            text="Usuario:",
            font=("Roboto", 15, "bold"),
            text_color="white",
        )
        self.lbl_usuario.grid(row=0, column=0, sticky="w", padx=5)

        self.lbl_rol = ctk.CTkLabel(
            self.frame,
            text="Rol:",
            font=("Roboto", 15, "bold"),
            text_color="white",
        )
        self.lbl_rol.grid(row=1, column=0, sticky="w", padx=5)

        # Botones
        self.btn_crear = ctk.CTkButton(
            self.frame,
            text="+ Crear nuevo usuario",
            width=170,
            height=40,
            fg_color=COLOR_BOTON,
            hover_color=COLOR_HOVER_OK,
            command=lambda: self.abrir_formulario("crear"),
        )
        self.btn_crear.grid(row=0, column=1, rowspan=2, padx=5)

        self.btn_editar = ctk.CTkButton(
            self.frame,
            text="Editar",
            width=170,
            height=40,
            fg_color=COLOR_BOTON,
            hover_color=COLOR_HOVER_OK,
            command=lambda: self.abrir_formulario("editar"),
        )
        self.btn_editar.grid(row=0, column=2, rowspan=2, padx=5)

        self.btn_eliminar = ctk.CTkButton(
            self.frame,
            text="Eliminar",
            width=170,
            height=40,
            fg_color=COLOR_BOTON,
            hover_color=COLOR_HOVER_PELIGRO,
            command=self.eliminar_usuario,
        )
        self.btn_eliminar.grid(row=0, column=3, rowspan=2, padx=5)

        # ---- Estilo de la tabla ----
        estilo = ttk.Style()
        estilo.theme_use("default")
        estilo.configure(
            "Custom.Treeview",
            background="#2b2b2b",
            foreground="white",
            fieldbackground="#2b2b2b",
            borderwidth=0,
            relief="flat",
            font=("Roboto", 10),
        )
        estilo.configure(
            "Custom.Treeview.Heading",
            background="#2b2b2b",
            foreground="#4b4b4b",
            font=("Roboto", 10, "bold"),
            relief="flat",
            borderwidth=1,
        )
        estilo.map("Custom.Treeview", background=[("selected", "gray20")])

        # ---- Tabla ----
        self.tabla = ttk.Treeview(
            master=self.ventana,
            columns=ENCABEZADOS,       # cuántas columnas tiene y cómo se identifican
            show="headings",           # muestra solo los encabezados
            style="Custom.Treeview",   # estilo personalizado
        )

        for encabezado in ENCABEZADOS:
            self.tabla.heading(encabezado, text=encabezado)  # texto visible del encabezado
            self.tabla.column(
                encabezado,
                anchor="center",
                width=ANCHO_COLUMNAS.get(encabezado, ANCHO_COLUMNA_DEFECTO),
            )

        self.tabla.pack(expand=True, fill="both", padx=10)
        self.tabla.bind("<<TreeviewSelect>>", self.click_fila)  # al clickear una fila

        self.cargar_datos()  # llena la tabla

    # ---- FUNCIONES BOTONES ---- 
    def abrir_formulario(self, modo):
        if modo == "crear":
            FormularioUsuario(self.ventana, self.cargar_datos)

        elif modo == "editar":
            if self.usuario_seleccionado is None:
                self.mostrar_error("Primero seleccioná un usuario")
                return

            FormularioUsuario(
                self.ventana,
                self.cargar_datos,
                self.usuario_seleccionado,
            )

    def eliminar_usuario(self):
        if self.usuario_seleccionado is None:
            self.mostrar_error("Primero seleccioná un usuario")
            return

        usuario = self.usuario_seleccionado[1]
        if not messagebox.askyesno("Confirmar", f"¿Eliminar al usuario '{usuario}'?"):
            return

        try:
            eliminado = self.controlador.eliminar_usuario(self.usuario_seleccionado[0])
        except ValueError as e:
            self.mostrar_error(str(e))
            return

        if eliminado:
            self.limpiar_seleccion()
            self.cargar_datos()
        else:
            self.mostrar_error("No se pudo eliminar el usuario")

    #---- FUNCIONES DE SELECCION ----
    def click_fila(self, event):  # Función conectada al evento
        seleccion = self.tabla.selection()  # tupla con los identificadores de las filas seleccionadas
        if not seleccion:
            return

        valores = self.tabla.item(seleccion[0], "values")  # datos de la fila: ("1", "admin", "1234", "Administrador")
        id_usuario = int(valores[0])
        usuario = self.controlador.traer_usuario(id_usuario)  # el controlador busca el usuario

        if usuario is not None:
            self.actualizar_seleccion(usuario)

    def actualizar_seleccion(self, usuario):
        self.lbl_usuario.configure(text=f"Usuario: {usuario[1]}")
        self.lbl_rol.configure(text=f"Rol: {usuario[3]}")
        self.usuario_seleccionado = usuario  # se guarda para editar o eliminar después

    def limpiar_seleccion(self):
        self.lbl_usuario.configure(text="Usuario:")
        self.lbl_rol.configure(text="Rol:")
        self.usuario_seleccionado = None


    # ---- FUNCIONES TABLA ----
    def cargar_datos(self):
        self.usuarios = self.controlador.traer_usuarios()  # lista de usuarios desde el controlador
        self.tabla.delete(*self.tabla.get_children())  # limpia la tabla

        for usuario in self.usuarios:
            self.tabla.insert(
                "", "end",
                values=(
                    usuario[0],  # id
                    usuario[1],  # usuario
                    usuario[2],  # contraseña
                    usuario[3],  # rol
                ),
            )

    @staticmethod
    def mostrar_error(mensaje):
        messagebox.showerror("Error", mensaje)