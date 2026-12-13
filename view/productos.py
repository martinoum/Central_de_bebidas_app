# Archivo de la vista de productos

# Importaciones
import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox
from controller.productoController import ProductoController
from view.formularioProducto import FormularioProducto 

class VentanaProducto:
    def __init__(self, ventana,rol):

        # ---- Propiedades ----
        self.ventana = ventana
        self.controlador = ProductoController()
        self.producto_seleccionado = None
        self.productos = []
        self.rol = rol

        # ---- Panel superior ----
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

        # ---- Labels ----
        self.lbl_id = ctk.CTkLabel(
            self.frame,
            text="ID:",
            font=("Roboto", 15, "bold"),
            text_color="white",
        )
        self.lbl_id.grid(row=0, column=0, sticky="w", padx=5)

        self.lbl_nombre = ctk.CTkLabel(
            self.frame,
            text="Nombre:",
            font=("Roboto", 15, "bold"),
            text_color="white",
        )
        self.lbl_nombre.grid(row=1, column=0, sticky="w", padx=5)

        # ---- Botones ----
        
        if self.rol == "Repositor" or self.rol == "Administrador":
        
            self.btn_crear = ctk.CTkButton(
                self.frame,
                text="+ Crear nuevo producto",
                width=170,
                height=40,
                fg_color="#2e2e2c",
                hover_color="#1e9e75",
                command=lambda: self.abrir_formulario("crear"),
            )
            self.btn_crear.grid(row=0, column=1, rowspan=2, padx=5)

            self.btn_editar = ctk.CTkButton(
                self.frame,
                text="Editar",
                width=170,
                height=40,
                fg_color="#2e2e2c",
                hover_color="#1e9e75",
                command=lambda: self.abrir_formulario("editar"),
            )
            self.btn_editar.grid(row=0, column=2, rowspan=2, padx=5)

            self.btn_eliminar = ctk.CTkButton(
                self.frame,
                text="Eliminar",
                width=170,
                height=40,
                fg_color="#2e2e2c",
                hover_color="#9e241e",
                command=self.eliminar_producto,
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
        encabezados = ["ID", "Nombre", "Categoria", "Costo", "Venta", "Stock", "Stock_Min"]

        self.tabla = ttk.Treeview(
            master=self.ventana,
            columns=encabezados,       # cuántas columnas tiene y cómo se identifican
            show="headings",           # muestra solo los encabezados
            style="Custom.Treeview",   # estilo personalizado
        )
        
                # ---- Aviso de stock bajo (oculto hasta que haga falta) ----
        self.lbl_alerta = ctk.CTkLabel(
            self.ventana,
            text="",
            fg_color="#9e241e",
            text_color="white",
            corner_radius=6,
            font=("Roboto", 13, "bold"),
            height=36,
        )
        self.tabla.tag_configure("stock_bajo", foreground="#ff6b6b")

        for encabezado in encabezados:
            self.tabla.heading(encabezado, text=encabezado)  # texto visible del encabezado

            if encabezado == "ID":
                ancho = 70
            else:
                ancho = 100

            self.tabla.column(encabezado, anchor="center", width=ancho)

        self.tabla.pack(expand=True, fill="both", padx=10)
        self.tabla.bind("<<TreeviewSelect>>", self.click_fila)  # al clickear una fila

        self.cargar_datos()  # llena la tabla

    def configurar_estilo(self):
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

    # ---- FUNCIONES DE LOS BOTONES ---- 
    def abrir_formulario(self, modo):
        if modo == "crear":
            FormularioProducto(self.ventana, self.cargar_datos)

        elif modo == "editar":
            if self.producto_seleccionado is None:
                self.mostrar_error("Primero seleccioná un producto")
                return

            FormularioProducto(
                self.ventana,
                self.cargar_datos,
                self.producto_seleccionado,
            )

    def eliminar_producto(self):
        if self.producto_seleccionado is None:
            self.mostrar_error("Primero seleccioná un producto")
            return

        producto = self.producto_seleccionado[1]
        if not messagebox.askyesno("Confirmar", f"¿Eliminar el producto '{producto}'?"):
            return

        if self.controlador.eliminar_producto(self.producto_seleccionado[0]):
            self.limpiar_seleccion()
            self.cargar_datos()
        else:
            self.mostrar_error("No se pudo eliminar el producto")

    # ---- FUNCIONES DE LA SELECCION ----

    def click_fila(self, _event):  # Función conectada al evento
        seleccion = self.tabla.selection()  # tupla con los identificadores de las filas seleccionadas
        if not seleccion:
            return

        valores = self.tabla.item(seleccion[0], "values")  # datos de la fila: ("1", "Coca Cola 2.5lts", "Gaseosas", 1200, 1500, 100 ,15)
        id_producto = int(valores[0])
        producto = self.controlador.traer_producto(id_producto)  # el controlador busca el producto

        if producto is not None:
            self.actualizar_seleccion(producto)

    def actualizar_seleccion(self, producto):
        self.lbl_id.configure(text=f"ID: {producto[0]}")
        self.lbl_nombre.configure(text=f"Nombre: {producto[1]}")
        self.producto_seleccionado = producto  # se guarda para editar o eliminar después

    def limpiar_seleccion(self):
        self.lbl_id.configure(text="ID:")
        self.lbl_nombre.configure(text="Nombre:")
        self.producto_seleccionado = None

    # ---- FUNCIONES DE LA TABLA ----
    def cargar_datos(self):
        self.productos = self.controlador.traer_productos()  # lista de productos desde el controlador
        self.tabla.delete(*self.tabla.get_children())  # limpia la tabla

        for producto in self.productos:
            if producto[5] <= producto[6]:
                etiquetas = ("stock_bajo",)
            else:
                etiquetas = ()

            self.tabla.insert(
                "", "end",
                values=producto,
                tags=etiquetas,
            )

        # Franja de aviso arriba de la tabla
        bajos = self.controlador.traer_stock_bajo()
        if bajos:
            self.lbl_alerta.configure(text=f"⚠  {len(bajos)} producto(s) con stock bajo")
            self.lbl_alerta.pack(fill="x", padx=10, pady=(0, 10), before=self.tabla)
        else:
            self.lbl_alerta.pack_forget()

    def mostrar_error(self,mensaje):
        messagebox.showerror("Error", mensaje)