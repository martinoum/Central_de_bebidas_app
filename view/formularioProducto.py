# Importaciones
import customtkinter as ctk
from controller.productoController import ProductoController
from tkinter import messagebox

class FormularioProducto:
    def __init__(self, ventana, actualizar_tabla, producto=None):  # 'producto' opcional

        # ---- Propiedades ----
        self.ventana = ventana
        self.actualizar_tabla = actualizar_tabla
        self.producto = producto
        self.controlador = ProductoController()
        self.CATEGORIAS = ["Gaseosas", "Cervezas", "Whisky", "Vodka", "Jugos"]

        if self.producto:
            self.modo = "editar"
            self.titulo = "Editar Producto"
        else:
            self.modo = "crear"
            self.titulo = "Crear Producto"

        # ---- Ventana ----
        self.card = ctk.CTkToplevel(master=self.ventana)
        self.card.title("Formulario")
        self.card.geometry("400x720")
        self.card.resizable(False, False)

        self.card.grid_columnconfigure(0, weight=1)
        self.card.grid_columnconfigure(1, weight=1)

        # ---- Título ----
        self.lbl_titulo = ctk.CTkLabel(
            self.card,
            text=self.titulo,
            font=("Roboto", 18, "bold"),
            text_color="white",
        )
        self.lbl_titulo.grid(
            row=0, column=0, columnspan=2,
            sticky="w",
            padx=20, pady=(20, 25),
        )

        # ---- Nombre ----
        self.lbl_nombre = ctk.CTkLabel(
            self.card,
            text="Nombre del producto",
            text_color="#9e9e9e",
            font=("Roboto", 12),
        )
        self.lbl_nombre.grid(
            row=1, column=0, columnspan=2,
            sticky="w",
            padx=20, pady=(0, 5),
        )

        self.entry_nombre = ctk.CTkEntry(
            self.card,
            placeholder_text="Coca Cola 1.5L",
            fg_color="#1e1e1e",
            border_color="#383838",
            height=38,
        )
        self.entry_nombre.grid(
            row=2, column=0, columnspan=2,
            sticky="ew",
            padx=20, pady=(0, 15),
        )

        # ---- Categoría ----
        self.lbl_categoria = ctk.CTkLabel(
            self.card,
            text="Categoría",
            text_color="#9e9e9e",
            font=("Roboto", 12),
        )
        self.lbl_categoria.grid(
            row=3, column=0, columnspan=2,
            sticky="w",
            padx=20, pady=(0, 5),
        )

        self.entry_categoria = ctk.CTkOptionMenu(
            self.card,
            values=self.CATEGORIAS,
            fg_color="#1e1e1e",
            button_color="#383838",
            button_hover_color="#505050",
            dropdown_fg_color="#1e1e1e",
            dropdown_hover_color="#383838",
            height=38,
        )
        self.entry_categoria.set(self.CATEGORIAS[0])  # placeholder
        self.entry_categoria.grid(
            row=4, column=0, columnspan=2,
            sticky="ew",
            padx=20, pady=(0, 15),
        )

        # ---- Valor de costo ----
        self.lbl_valor_costo = ctk.CTkLabel(
            self.card,
            text="Valor de costo",
            text_color="#9e9e9e",
            font=("Roboto", 12),
        )
        self.lbl_valor_costo.grid(
            row=5, column=0, columnspan=2,
            sticky="w",
            padx=20, pady=(0, 5),
        )

        self.entry_valor_costo = ctk.CTkEntry(
            self.card,
            placeholder_text="0.00",
            fg_color="#1e1e1e",
            border_color="#383838",
            height=38,
        )
        self.entry_valor_costo.grid(
            row=6, column=0, columnspan=2,
            sticky="ew",
            padx=20, pady=(0, 15),
        )

        # ---- Valor de venta ----
        self.lbl_valor_venta = ctk.CTkLabel(
            self.card,
            text="Valor de venta",
            text_color="#9e9e9e",
            font=("Roboto", 12),
        )
        self.lbl_valor_venta.grid(
            row=7, column=0, columnspan=2,
            sticky="w",
            padx=20, pady=(0, 5),
        )

        self.entry_valor_venta = ctk.CTkEntry(
            self.card,
            placeholder_text="0.00",
            fg_color="#1e1e1e",
            border_color="#383838",
            height=38,
        )
        self.entry_valor_venta.grid(
            row=8, column=0, columnspan=2,
            sticky="ew",
            padx=20, pady=(0, 15),
        )

        # ---- Stock ----
        self.lbl_stock = ctk.CTkLabel(
            self.card,
            text="Stock",
            text_color="#9e9e9e",
            font=("Roboto", 12),
        )
        self.lbl_stock.grid(
            row=9, column=0, columnspan=2,
            sticky="w",
            padx=20, pady=(0, 5),
        )

        self.entry_stock = ctk.CTkEntry(
            self.card,
            placeholder_text="0",
            fg_color="#1e1e1e",
            border_color="#383838",
            height=38,
        )
        self.entry_stock.grid(
            row=10, column=0, columnspan=2,
            sticky="ew",
            padx=20, pady=(0, 15),
        )

        # ---- Stock mínimo ----
        self.lbl_stock_minimo = ctk.CTkLabel(
            self.card,
            text="Stock mínimo",
            text_color="#9e9e9e",
            font=("Roboto", 12),
        )
        self.lbl_stock_minimo.grid(
            row=11, column=0, columnspan=2,
            sticky="w",
            padx=20, pady=(0, 5),
        )

        self.entry_stock_minimo = ctk.CTkEntry(
            self.card,
            placeholder_text="0",
            fg_color="#1e1e1e",
            border_color="#383838",
            height=38,
        )
        self.entry_stock_minimo.grid(
            row=12, column=0, columnspan=2,
            sticky="ew",
            padx=20, pady=(0, 15),
        )

        # ---- Botones ----
        self.btn_cancelar = ctk.CTkButton(
            self.card,
            text="Cancelar",
            fg_color="transparent",
            border_width=1,
            border_color="#444444",
            hover_color="#333333",
            height=40,
            command=self.card.destroy,
        )
        self.btn_cancelar.grid(
            row=13, column=0,
            sticky="ew",
            padx=(20, 5), pady=(15, 20),
        )

        self.btn_guardar = ctk.CTkButton(
            self.card,
            text="✓  Guardar",
            fg_color="#1e9e75",
            hover_color="#18805e",
            text_color="white",
            height=40,
            command=self.crear_producto,
        )
        self.btn_guardar.grid(
            row=13, column=1,
            sticky="ew",
            padx=(5, 20), pady=(15, 20),
        )

        # ---- Carga de datos al editar ----
        if self.producto is not None:
            self.cargar_datos()
            
    # ---- FUNCIONES DEL FORMULARIO ----
    def cargar_datos(self):
        """Rellena los campos con los datos del producto (id, nombre, categoria, valor_costo, valor_venta, stock, stock_minimo)."""
        self.entry_nombre.insert("end", self.producto[1])
        self.entry_categoria.set(self.producto[2])
        self.entry_valor_costo.insert("end", self.producto[3])
        self.entry_valor_venta.insert("end", self.producto[4])
        self.entry_stock.insert("end", self.producto[5])
        self.entry_stock_minimo.insert("end", self.producto[6])
        
    def crear_producto(self):
        """Toma los datos del formulario y los pasa al controlador."""
        nombre = self.entry_nombre.get().strip()
        categoria = self.entry_categoria.get().strip()
        valor_costo = self.entry_valor_costo.get().strip()
        valor_venta = self.entry_valor_venta.get().strip()
        stock = self.entry_stock.get().strip()
        stock_minimo = self.entry_stock_minimo.get().strip()

        try:
            if self.modo == "editar":
                validado = self.controlador.editar_producto(self.producto[0], nombre, categoria, valor_costo, valor_venta, stock, stock_minimo)
                mensaje = "Producto editado"
            else:
                validado = self.controlador.crear_producto(nombre, categoria, valor_costo, valor_venta, stock, stock_minimo)
                mensaje = "Producto creado"
        except ValueError as e:
            messagebox.showwarning("Datos inválidos", str(e), parent=self.card)
            return

        if validado:
            messagebox.showinfo("Éxito", mensaje, parent=self.card)
            self.actualizar_tabla()
            self.card.destroy()
        else:
            messagebox.showerror("Error", "No se pudo guardar el producto", parent=self.card)