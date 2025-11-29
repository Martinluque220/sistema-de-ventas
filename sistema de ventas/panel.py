# panel.py
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import mysql.connector
from mysql.connector import Error
import sys
import traceback
import os
from carrito import carrito, agregar_producto, mostrar_formulario_venta

if getattr(sys, 'frozen', False):
    BASE_PATH = sys._MEIPASS
else:
    BASE_PATH = os.path.dirname(__file__)

FACTURAS_PATH = os.path.join(BASE_PATH, "facturas")
if not os.path.exists(FACTURAS_PATH):
    os.makedirs(FACTURAS_PATH)


def formatear_precio(precio):
    try:
        return f"${precio:,.0f}".replace(",", ".")
    except:
        return str(precio)


def conectar():
    try:
        conexion = mysql.connector.connect(
            host='127.0.0.1',
            user='root',
            password='',
            database='sistema_ventas',
            port=3306,
            use_pure=True,
            autocommit=True
        )
        print("✅ Conectado a la base de datos correctamente")
        return conexion
    except Error as e:
        print("❌ Error al conectar:", e)
        return None


def cargar_productos(tree):
    conexion = conectar()
    if conexion:
        try:
            cursor = conexion.cursor()
            cursor.execute("SELECT idProducto, nombre, precio, stock, descripcion FROM productos")
            registros = cursor.fetchall()
            for item in tree.get_children():
                tree.delete(item)
            for fila in registros:
                idProducto, nombre, precio, stock, descripcion = fila
                precio_formateado = "{:,.0f}".format(float(precio)).replace(",", ".")
                tree.insert("", "end", values=(idProducto, nombre, precio_formateado, stock, descripcion))
        except Error as e:
            print("❌ Error al cargar productos:", e)
        finally:
            conexion.close()


def buscar_producto(tree, entry_buscar):
    busqueda = entry_buscar.get()
    conexion = conectar()
    if conexion:
        try:
            cursor = conexion.cursor()
            query = "SELECT idProducto, nombre, precio, stock, descripcion FROM productos WHERE nombre LIKE %s"
            cursor.execute(query, ('%' + busqueda + '%',))
            registros = cursor.fetchall()
            for item in tree.get_children():
                tree.delete(item)
            for fila in registros:
                tree.insert("", "end", values=fila)
        except Error as e:
            print("❌ Error al buscar:", e)
        finally:
            conexion.close()


def limpiar_carrito(tree_carrito):
    if not carrito:
        messagebox.showinfo("Info", "El carrito ya está vacío.")
        return
    if messagebox.askyesno("Confirmar", "¿Desea limpiar todo el carrito?"):
        carrito.clear()
        actualizar_carrito(tree_carrito)


def agregar_seleccion(tree, tree_carrito):
    seleccion = tree.selection()
    if not seleccion:
        messagebox.showwarning("Atención", "Seleccioná un producto primero.")
        return
    for item in seleccion:
        valores = tree.item(item, "values")
        idProducto, nombre, precio, stock, descripcion = valores
        try:
            idProducto = int(idProducto)
            precio = float(precio.replace(".", ""))
            stock = int(stock)
        except ValueError:
            messagebox.showerror("Error", "Error al leer los datos del producto.")
            return
        cantidad = simpledialog.askinteger(
            "Cantidad",
            f"Ingrese cantidad para {nombre} (Stock: {stock})",
            minvalue=1,
            maxvalue=stock
        )
        if cantidad:
            agregar_producto(carrito, {"idProducto": idProducto, "nombre": nombre, "precio": precio}, cantidad)
    actualizar_carrito(tree_carrito)


def actualizar_carrito(tree_carrito):
    tree_carrito.delete(*tree_carrito.get_children())
    total = 0
    for item in carrito:
        subtotal = item["precio"] * item["cantidad"]
        total += subtotal
        tree_carrito.insert("", "end", values=(
            item["nombre"],
            item["cantidad"],
            formatear_precio(item["precio"]),
            formatear_precio(subtotal)
        ))
    lbl_total.config(text=f"Total: {formatear_precio(total)}")


def ver_descripcion_completa(texto):
    ventana = tk.Toplevel()
    ventana.title("Descripción completa")
    ventana.geometry("500x300")
    tk.Label(ventana, text=texto, wraplength=480, justify="left", anchor="nw").pack(fill=tk.BOTH, expand=True, padx=10, pady=10)


def iniciar_panel():
    global lbl_total
    try:
        root = tk.Tk()
        root.title("Panel del Vendedor - Sistema de Ventas")
        root.geometry("900x650")  # Ajustado para notebooks

        # === SCROLL GENERAL ===
        canvas = tk.Canvas(root)
        scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)
        frame = tk.Frame(canvas)

        frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # --- TÍTULO ---
        tk.Label(frame, text="Panel del Vendedor", font=("Arial", 16, "bold")).pack(pady=10)

        # --- Búsqueda ---
        frame_buscar = tk.Frame(frame)
        frame_buscar.pack(pady=5)
        tk.Label(frame_buscar, text="Buscar producto:").pack(side=tk.LEFT, padx=5)
        entry_buscar = tk.Entry(frame_buscar)
        entry_buscar.pack(side=tk.LEFT, padx=5)

        tree = ttk.Treeview(
            frame,
            columns=("ID", "Nombre", "Precio", "Stock", "Descripcion"),
            show="headings",
            height=8
        )
        tree.heading("ID", text="ID Producto")
        tree.heading("Nombre", text="Nombre")
        tree.heading("Precio", text="Precio")
        tree.heading("Stock", text="Stock")
        tree.heading("Descripcion", text="Descripción")
        tree.column("Descripcion", width=200)
        tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        tk.Button(frame_buscar, text="Buscar", command=lambda: buscar_producto(tree, entry_buscar)).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_buscar, text="Recargar lista", command=lambda: cargar_productos(tree)).pack(side=tk.LEFT, padx=5)

        # --- Panel de precio ---
        frame_precio = tk.LabelFrame(frame, text="Simulador de Precio por Forma de Pago", font=("Arial", 12, "bold"))
        frame_precio.pack(fill=tk.X, padx=10, pady=5)
        frame_precio.pack_forget()

        tk.Label(frame_precio, text="Forma de pago:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        combo_forma = ttk.Combobox(frame_precio, values=["Efectivo", "Débito", "Crédito"], state="readonly", width=15)
        combo_forma.grid(row=0, column=1, padx=5, pady=5)
        combo_forma.current(0)

        tk.Label(frame_precio, text="Descuento (%):").grid(row=0, column=2, padx=5, pady=5, sticky="w")
        entry_descuento = tk.Entry(frame_precio, width=5)
        entry_descuento.grid(row=0, column=3, padx=5, pady=5)
        entry_descuento.insert(0, "0")

        tk.Label(frame_precio, text="Cuotas:").grid(row=0, column=4, padx=5, pady=5, sticky="w")
        entry_cuotas = tk.Entry(frame_precio, width=5)
        entry_cuotas.grid(row=0, column=5, padx=5, pady=5)
        entry_cuotas.insert(0, "1")

        lbl_precio_final = tk.Label(frame_precio, text="Precio final: $0.000", font=("Arial", 12, "bold"))
        lbl_precio_final.grid(row=1, column=0, columnspan=6, padx=5, pady=10, sticky="w")

        # --- Descripción ---
        frame_descripcion = tk.LabelFrame(frame, text="Descripción del Producto", font=("Arial", 12, "bold"))
        frame_descripcion.pack(fill=tk.X, padx=10, pady=5)
        txt_descripcion = tk.Label(frame_descripcion, text="", wraplength=850, justify="left", anchor="w")
        txt_descripcion.pack(fill=tk.X, padx=10, pady=5)
        tk.Button(frame_descripcion, text="Ver descripción completa", command=lambda: ver_descripcion_completa(txt_descripcion["text"])).pack(pady=5)

        def actualizar_precio(event=None):
            seleccion = tree.selection()
            if not seleccion:
                frame_precio.pack_forget()
                return
            item = tree.item(seleccion[0], "values")

            try:
                precio = float(item[2].replace(".", ""))
            except:
                precio = 0

            forma = combo_forma.get()
            try:
                descuento = float(entry_descuento.get() or 0)
            except:
                descuento = 0

            try:
                cuotas = int(entry_cuotas.get() or 1)
            except:
                cuotas = 1

            total_final = precio
            if forma in ["Efectivo", "Débito"]:
                total_final = precio * (1 - descuento / 100)

            valor_cuota = total_final / cuotas
            lbl_precio_final.config(
                text=f"Precio final: {formatear_precio(total_final)} | {cuotas} cuota(s) de {formatear_precio(valor_cuota)}"
            )

            frame_precio.pack(fill=tk.X, padx=10, pady=5)

            try:
                descripcion = item[4]
            except:
                descripcion = "Sin descripción disponible."

            txt_descripcion.config(text=descripcion)

        tree.bind("<<TreeviewSelect>>", actualizar_precio)
        combo_forma.bind("<<ComboboxSelected>>", actualizar_precio)
        entry_descuento.bind("<KeyRelease>", actualizar_precio)
        entry_cuotas.bind("<KeyRelease>", actualizar_precio)

        # --- Carrito ---
        tk.Label(frame, text="Carrito", font=("Arial", 14, "bold")).pack(pady=5)

        tree_carrito = ttk.Treeview(frame,
                                    columns=("Producto", "Cantidad", "Precio Unit.", "Subtotal"),
                                    show="headings",
                                    height=6)
        tree_carrito.heading("Producto", text="Producto")
        tree_carrito.heading("Cantidad", text="Cantidad")
        tree_carrito.heading("Precio Unit.", text="Precio Unitario")
        tree_carrito.heading("Subtotal", text="Subtotal")
        tree_carrito.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        frame_acciones = tk.Frame(frame)
        frame_acciones.pack(pady=5)

        lbl_total = tk.Label(frame_acciones, text="Total: $0.000", font=("Arial", 12, "bold"))
        lbl_total.pack(side=tk.LEFT, padx=10)

        tk.Button(frame_acciones, text="Limpiar Carrito", command=lambda: limpiar_carrito(tree_carrito),
                  bg="#f44336", fg="white").pack(side=tk.LEFT, padx=5)

        tk.Button(frame_acciones, text="Agregar al carrito",
                  command=lambda: agregar_seleccion(tree, tree_carrito)).pack(side=tk.LEFT, padx=5)

        tk.Button(frame, text="Generar Factura",
                  command=lambda: mostrar_formulario_venta(root, carrito, conectar)).pack(pady=10)

        cargar_productos(tree)
        root.mainloop()

    except Exception:
        print("🚨 ERROR NO CONTROLADO:")
        traceback.print_exc()
        messagebox.showerror("Error", "Ocurrió un error inesperado. Revisa la consola para más detalles.")
        sys.exit(1)