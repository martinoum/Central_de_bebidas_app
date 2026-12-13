# Archivo de la vista de ventas

# Importaciones
from pathlib import Path
import shutil
import customtkinter as ctk
from tkinter import filedialog, ttk
from tkinter import messagebox
from controller.ventaController import VentaController


class VentanaVenta:
    def __init__(self, ventana):

        # ---- Propiedades ----
        self.ventana = ventana
        self.controlador = VentaController()

        # ---- Panel superior: carga de productos ----
        self.frame = ctk.CTkFrame(
            self.ventana,
            fg_color="transparent",
            border_width=1,
            border_color="#333333",
            height=80,
        )
        self.frame.pack(fill="both", padx=10, pady=10)

        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_columnconfigure(1, weight=1)

        # ID del producto
        self.lbl_id = ctk.CTkLabel(
            self.frame,
            text="ID del producto",
            text_color="#9e9e9e",
            font=("Roboto", 12),
        )
        self.lbl_id.grid(row=0, column=0, sticky="w", padx=10, pady=(10, 0))

        self.entry_id = ctk.CTkEntry(
            self.frame,
            placeholder_text="1",
            fg_color="#1e1e1e",
            border_color="#383838",
            height=38,
        )
        self.entry_id.grid(row=1, column=0, sticky="ew", padx=10, pady=(0, 10))

        # Cantidad
        self.lbl_cantidad = ctk.CTkLabel(
            self.frame,
            text="Cantidad",
            text_color="#9e9e9e",
            font=("Roboto", 12),
        )
        self.lbl_cantidad.grid(row=0, column=1, sticky="w", padx=10, pady=(10, 0))

        self.entry_cantidad = ctk.CTkEntry(
            self.frame,
            placeholder_text="1",
            fg_color="#1e1e1e",
            border_color="#383838",
            height=38,
        )
        self.entry_cantidad.grid(row=1, column=1, sticky="ew", padx=10, pady=(0, 10))

        # Botones
        self.btn_agregar = ctk.CTkButton(
            self.frame,
            text="+ Agregar",
            width=140,
            height=40,
            fg_color="#2e2e2c",
            hover_color="#1e9e75",
            command=self.agregar_producto,
        )
        self.btn_agregar.grid(row=0, column=2, rowspan=2, padx=5)

        self.btn_quitar = ctk.CTkButton(
            self.frame,
            text="Quitar",
            width=140,
            height=40,
            fg_color="#2e2e2c",
            hover_color="#9e241e",
            command=self.quitar_producto,
        )
        self.btn_quitar.grid(row=0, column=3, rowspan=2, padx=5)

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

        # ---- Tabla del carrito ----
        encabezados = ["ID", "Producto", "Precio", "Cantidad", "Subtotal"]

        self.tabla = ttk.Treeview(
            master=self.ventana,
            columns=encabezados,
            show="headings",
            style="Custom.Treeview",
        )

        for encabezado in encabezados:
            self.tabla.heading(encabezado, text=encabezado)

            if encabezado == "ID":
                ancho = 70
            else:
                ancho = 100

            self.tabla.column(encabezado, anchor="center", width=ancho)

        self.tabla.pack(expand=True, fill="both", padx=10)

        # ---- Panel inferior: total y acciones ----
        self.frame_total = ctk.CTkFrame(
            self.ventana,
            fg_color="transparent",
            border_width=1,
            border_color="#333333",
            height=80,
        )
        self.frame_total.pack(fill="x", padx=10, pady=10)
        self.frame_total.grid_columnconfigure(0, weight=1)

        self.lbl_total = ctk.CTkLabel(
            self.frame_total,
            text="Total: $0.00",
            font=("Roboto", 20, "bold"),
            text_color="white",
        )
        self.lbl_total.grid(row=0, column=0, sticky="w", padx=15, pady=15)

        self.btn_vaciar = ctk.CTkButton(
            self.frame_total,
            text="Vaciar carrito",
            width=150,
            height=40,
            fg_color="#2e2e2c",
            hover_color="#9e241e",
            command=self.vaciar_carrito,
        )
        self.btn_vaciar.grid(row=0, column=1, padx=5, pady=10)

        self.btn_confirmar = ctk.CTkButton(
            self.frame_total,
            text="✓  Confirmar venta",
            width=180,
            height=40,
            fg_color="#1e9e75",
            hover_color="#18805e",
            text_color="white",
            command=self.confirmar_venta,
        )
        self.btn_confirmar.grid(row=0, column=2, padx=(5, 15), pady=10)

        self.btn_descargar_ticket = ctk.CTkButton(
            self.frame_total,
            text="Descargar ticket",
            width=160,
            height=40,
            fg_color="#2e2e2c",
            hover_color="#1e9e75",
            command=self.descargar_ticket,
        )
        self.btn_descargar_ticket.grid(row=0, column=3, padx=(5, 15), pady=10)

    # ---- FUNCIONES DE ENTRADA ----
    def leer_numeros(self, usar_fila_seleccionada=False):
        """Devuelve (id_producto, cantidad) o None si los datos no son válidos."""
        try:
            if usar_fila_seleccionada and self.tabla.selection():
                id_producto = int(self.tabla.selection()[0])  # el iid de la fila es el id
            else:
                id_producto = int(self.entry_id.get().strip())

            texto_cantidad = self.entry_cantidad.get().strip()
            if texto_cantidad == "":
                cantidad = 1
            else:
                cantidad = int(texto_cantidad)
        except ValueError:
            messagebox.showwarning(
                "Datos inválidos", "El ID y la cantidad deben ser números enteros"
            )
            return None

        return id_producto, cantidad

    # ---- FUNCIONES BOTONES ----
    def agregar_producto(self):
        datos = self.leer_numeros()
        if datos is None:
            return

        try:
            self.controlador.agregar_producto(datos[0], datos[1])
        except ValueError as e:
            messagebox.showwarning("No se pudo agregar", str(e))
            return

        self.entry_id.delete(0, "end")
        self.entry_cantidad.delete(0, "end")
        self.entry_id.focus()
        self.cargar_datos()

    def quitar_producto(self):
        datos = self.leer_numeros(usar_fila_seleccionada=True)
        if datos is None:
            return

        try:
            self.controlador.quitar_producto(datos[0], datos[1])
        except ValueError as e:
            messagebox.showwarning("No se pudo quitar", str(e))
            return

        self.cargar_datos()

    def vaciar_carrito(self):
        if not self.controlador.carrito:
            return

        if not messagebox.askyesno("Confirmar", "¿Vaciar el carrito?"):
            return

        self.controlador.vaciar_carrito()
        self.cargar_datos()

    def confirmar_venta(self):
        try:
            total = self.controlador.calcular_total()
            if not messagebox.askyesno("Confirmar", f"¿Registrar la venta por ${total:.2f}?"):
                return
            ok = self.controlador.confirmar_venta()
        except ValueError as e:
            messagebox.showwarning("No se pudo confirmar", str(e))
            return

        if ok:
            messagebox.showinfo("Éxito", "Venta registrada con éxito")
            self.cargar_datos()
        else:
            messagebox.showerror("Error", "No se pudo registrar la venta")

    def descargar_ticket(self):
        archivo_ticket = Path(__file__).resolve().parent.parent / "ticket.txt"
        if not archivo_ticket.is_file():
            messagebox.showerror(
                "Ticket no encontrado",
                "Todavía no hay un ticket generado para descargar.",
                parent=self.ventana,
            )
            return

        destino = filedialog.asksaveasfilename(
            title="Guardar ticket",
            initialdir=str(Path.home()),
            initialfile=archivo_ticket.name,
            defaultextension=".txt",
            filetypes=[("Archivos de texto", "*.txt")],
            parent=self.ventana,
        )
        if not destino:
            return

        ruta_destino = Path(destino)
        if ruta_destino.resolve() == archivo_ticket.resolve():
            messagebox.showinfo(
                "Ticket disponible",
                f"El ticket ya se encuentra en:\n{archivo_ticket}",
                parent=self.ventana,
            )
            return

        try:
            shutil.copyfile(archivo_ticket, ruta_destino)
        except OSError as error:
            messagebox.showerror(
                "Error al guardar",
                f"No se pudo guardar el ticket:\n{error}",
                parent=self.ventana,
            )
            return

        messagebox.showinfo(
            "Ticket guardado",
            f"El ticket se guardó en:\n{ruta_destino}",
            parent=self.ventana,
        )

    # ---- FUNCIONES TABLA ----
    def cargar_datos(self):
        self.tabla.delete(*self.tabla.get_children())  # limpia la tabla

        for item in self.controlador.carrito:
            self.tabla.insert(
                "", "end",
                iid=str(item["id_producto"]),  # guarda el id para usarlo al quitar
                values=(
                    item["id_producto"],
                    item["nombre"],
                    f"${item['precio']:.2f}",
                    item["cantidad"],
                    f"${item['subtotal']:.2f}",
                ),
            )

        self.lbl_total.configure(text=f"Total: ${self.controlador.calcular_total():.2f}")