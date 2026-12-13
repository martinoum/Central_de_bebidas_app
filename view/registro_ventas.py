# Archivo de la vista del historial de ventas

# Importaciones
import customtkinter as ctk
from tkinter import ttk
from controller.ventaController import VentaController


class VentanaRegistro:
    def __init__(self, ventana):

        # ---- Propiedades ----
        self.ventana = ventana
        self.controlador = VentaController()

        # ---- Panel superior: resumen ----
        self.frame = ctk.CTkFrame(
            self.ventana,
            fg_color="transparent",
            border_width=1,
            border_color="#333333",
            height=80,
        )
        self.frame.pack(fill="x", padx=10, pady=10)
        self.frame.grid_columnconfigure(0, weight=1)

        self.lbl_cantidad = ctk.CTkLabel(
            self.frame,
            text="Ventas realizadas: 0",
            font=("Roboto", 15, "bold"),
            text_color="white",
        )
        self.lbl_cantidad.grid(row=0, column=0, sticky="w", padx=15, pady=(10, 0))

        self.lbl_total = ctk.CTkLabel(
            self.frame,
            text="Total vendido: $0.00",
            font=("Roboto", 15, "bold"),
            text_color="white",
        )
        self.lbl_total.grid(row=1, column=0, sticky="w", padx=15, pady=(0, 10))

        self.btn_actualizar = ctk.CTkButton(
            self.frame,
            text="Actualizar",
            width=150,
            height=40,
            fg_color="#2e2e2c",
            hover_color="#1e9e75",
            command=self.cargar_datos,
        )
        self.btn_actualizar.grid(row=0, column=1, rowspan=2, padx=15)

        # ---- Estilo de las tablas ----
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

        # ---- Tabla de ventas ----
        encabezados_ventas = ["ID", "Fecha", "Total"]

        self.tabla_ventas = ttk.Treeview(
            master=self.ventana,
            columns=encabezados_ventas,
            show="headings",
            style="Custom.Treeview",
            height=8,
        )

        for encabezado in encabezados_ventas:
            self.tabla_ventas.heading(encabezado, text=encabezado)

            if encabezado == "ID":
                ancho = 70
            else:
                ancho = 150

            self.tabla_ventas.column(encabezado, anchor="center", width=ancho)

        self.tabla_ventas.pack(expand=True, fill="both", padx=10)
        self.tabla_ventas.bind("<<TreeviewSelect>>", self.click_fila)

        # ---- Título del detalle ----
        self.lbl_detalle = ctk.CTkLabel(
            self.ventana,
            text="Detalle de la venta: seleccioná una venta",
            font=("Roboto", 13, "bold"),
            text_color="white",
        )
        self.lbl_detalle.pack(anchor="w", padx=15, pady=(10, 5))

        # ---- Tabla de detalle ----
        encabezados_detalle = ["ID", "Producto", "Cantidad", "Precio", "Subtotal"]

        self.tabla_detalle = ttk.Treeview(
            master=self.ventana,
            columns=encabezados_detalle,
            show="headings",
            style="Custom.Treeview",
            height=6,
        )

        for encabezado in encabezados_detalle:
            self.tabla_detalle.heading(encabezado, text=encabezado)

            if encabezado == "ID":
                ancho = 70
            else:
                ancho = 120

            self.tabla_detalle.column(encabezado, anchor="center", width=ancho)

        self.tabla_detalle.pack(expand=True, fill="both", padx=10, pady=(0, 10))

        self.cargar_datos()  # llena la tabla

    # ---- FUNCIONES DE SELECCION ----
    def click_fila(self, event):
        seleccion = self.tabla_ventas.selection()
        if not seleccion:
            return

        id_venta = int(seleccion[0])  # el iid de la fila es el id de la venta
        detalle = self.controlador.traer_detalle(id_venta)

        self.tabla_detalle.delete(*self.tabla_detalle.get_children())

        for fila in detalle:
            nombre = fila[1] if fila[1] is not None else "(producto eliminado)"
            self.tabla_detalle.insert(
                "", "end",
                values=(
                    fila[0],               # id producto
                    nombre,                # nombre
                    fila[2],               # cantidad
                    f"${fila[3]:.2f}",     # precio unitario
                    f"${fila[4]:.2f}",     # subtotal
                ),
            )

        self.lbl_detalle.configure(text=f"Detalle de la venta #{id_venta}")

    # ---- FUNCIONES TABLA ----
    def cargar_datos(self):
        ventas = self.controlador.traer_ventas()

        self.tabla_ventas.delete(*self.tabla_ventas.get_children())
        self.tabla_detalle.delete(*self.tabla_detalle.get_children())
        self.lbl_detalle.configure(text="Detalle de la venta: seleccioná una venta")

        total_vendido = 0
        for venta in ventas:
            self.tabla_ventas.insert(
                "", "end",
                iid=str(venta[0]),  # guarda el id para pedir el detalle
                values=(
                    venta[0],              # id
                    venta[1],              # fecha
                    f"${venta[2]:.2f}",    # total
                ),
            )
            total_vendido = total_vendido + venta[2]

        self.lbl_cantidad.configure(text=f"Ventas realizadas: {len(ventas)}")
        self.lbl_total.configure(text=f"Total vendido: ${total_vendido:.2f}")