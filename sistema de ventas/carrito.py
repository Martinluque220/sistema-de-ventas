# carrito.py
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import mysql.connector
from mysql.connector import Error
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.utils import ImageReader
from PIL import Image
import os
import sys

# ============================================================
# 🔧 RUTAS COMPATIBLES PARA .EXE
# ============================================================
if getattr(sys, 'frozen', False):
    BASE_PATH = sys._MEIPASS       # Cuando es .exe
else:
    BASE_PATH = os.path.dirname(__file__)   # Cuando es .py normal

FACTURAS_PATH = os.path.join(BASE_PATH, "facturas")
if not os.path.exists(FACTURAS_PATH):
    os.makedirs(FACTURAS_PATH)

LOGO_PATH = os.path.join(BASE_PATH, "compragamer.png")
# ============================================================

# === FORMATO DE PRECIOS ARGENTINO ===
def formato_pesos(valor):
    try:
        return f"${valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    except:
        return f"${valor}"

# --- Carrito global ---
carrito = []

# --- Agregar producto ---
def agregar_producto(carrito, producto, cantidad):
    for item in carrito:
        if item["idProducto"] == producto["idProducto"]:
            item["cantidad"] += cantidad
            return
    producto["cantidad"] = cantidad
    carrito.append(producto)

# --- Registrar venta y generar factura ---
def registrar_venta_y_factura(carrito, conectar, cliente_info, forma_pago="Efectivo", cuotas=1, vendedor="Desconocido", descuento=0, valor_cuota=0, recargo=0):
    if not carrito:
        messagebox.showwarning("Atención", "El carrito está vacío.")
        return

    conexion = conectar()
    cursor = conexion.cursor()

    # --- Cliente ---
    nombre = cliente_info.get("nombre")
    email = cliente_info.get("email", "")
    telefono = cliente_info.get("telefono", "")

    # Verificar si el cliente existe
    cursor.execute("SELECT idCliente, email, telefono FROM clientes WHERE nombre=%s", (nombre,))
    cliente = cursor.fetchone()
    if cliente:
        idCliente = cliente[0]
        if cliente_info.get("existente"):
            email = cliente[1]
            telefono = cliente[2]
    else:
        cursor.execute("INSERT INTO clientes(nombre,email,telefono) VALUES (%s,%s,%s)", (nombre,email,telefono))
        conexion.commit()
        idCliente = cursor.lastrowid

    # --- Calcular total según forma de pago y recargo/descuento ---
    total = sum([item["precio"] * item["cantidad"] for item in carrito])

    # Si es crédito: aplicar recargo sobre el total
    if forma_pago == "Crédito":
        total_final = total * (1 + (recargo or 0) / 100)
    # Si es efectivo o débito: aplicar descuento
    elif forma_pago in ["Efectivo", "Débito"]:
        total_final = total * (1 - (descuento or 0) / 100)
    else:
        total_final = total

    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # --- Insertar venta ---
    cursor.execute("INSERT INTO venta(idCliente,fecha,total,vendedor) VALUES (%s,%s,%s,%s)",
                   (idCliente, fecha, total_final, vendedor))
    conexion.commit()
    idVenta = cursor.lastrowid

    # --- Insertar factura ---
    cursor.execute("INSERT INTO factura(idVenta,fecha,total,formaPago) VALUES (%s,%s,%s,%s)",
                   (idVenta, fecha, total_final, forma_pago))
    conexion.commit()

    # --- Actualizar stock ---
    for item in carrito:
        cursor.execute("UPDATE productos SET stock=stock-%s WHERE idProducto=%s",
                       (item["cantidad"], item["idProducto"]))
    conexion.commit()
    conexion.close()

    # --- Generar PDF ---
    # calcular valor_cuota real para la factura (si no se pasó)
    valor_cuota_real = valor_cuota if valor_cuota and cuotas > 0 else (total_final / cuotas if cuotas > 1 else total_final)

    generar_pdf_factura(
        idVenta, carrito, forma_pago, total_final, cuotas,
        valor_cuota_real,
        vendedor, cliente_info, descuento,
        recargo
    )

    carrito.clear()
    messagebox.showinfo("Éxito", f"Factura generada como Factura_{idVenta}.pdf")


# --- Generar PDF profesional ---
def generar_pdf_factura(idVenta, carrito, forma, total_final, cuotas, valor_cuota, vendedor, cliente_info=None, descuento=0, recargo=0):
    nombre_pdf = os.path.join(FACTURAS_PATH, f"Factura_{idVenta}.pdf")
    c = canvas.Canvas(nombre_pdf, pagesize=A4)
    ancho, alto = A4

    # --- Logo ---
    if os.path.exists(LOGO_PATH):
        img = Image.open(LOGO_PATH)
        ancho_original, alto_original = img.size
        max_ancho = 100
        escala = max_ancho / ancho_original
        ancho_logo = ancho_original * escala
        alto_logo = alto_original * escala

        logo = ImageReader(LOGO_PATH)
        c.drawImage(logo, 50, alto-90, width=ancho_logo, height=alto_logo)

    # --- Encabezado ---
    c.setFont("Helvetica-Bold", 20)
    c.drawString(200, alto-50, "Compra Gamer S.A.")
    c.setFont("Helvetica", 12)
    c.setFillColor(colors.grey)
    c.drawString(200, alto-70, "Factura oficial de venta")
    c.setFillColor(colors.black)
    c.drawString(450, alto-50, f"Factura N°: {idVenta}")
    c.drawString(450, alto-65, f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # --- Datos cliente ---
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, alto-120, "Datos del Cliente:")
    c.setFont("Helvetica", 12)

    y = alto-140
    if cliente_info:
        c.drawString(60, y, f"Nombre: {cliente_info.get('nombre','')}")
        y -= 15
        c.drawString(60, y, f"Email: {cliente_info.get('email','')}")
        y -= 15
        c.drawString(60, y, f"Teléfono: {cliente_info.get('telefono','')}")
    y -= 30
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y-12, f"Vendedor: {vendedor}")

    # --- Tabla productos ---
    y -= 40
    c.setFont("Helvetica-Bold", 12)
    c.setFillColor(colors.lightgrey)
    c.rect(50, y, 500, 20, fill=True, stroke=False)
    c.setFillColor(colors.black)
    c.drawString(55, y+5, "Producto")
    c.drawString(250, y+5, "Cantidad")
    c.drawString(350, y+5, "Precio Unit.")
    c.drawString(450, y+5, "Subtotal")
    y -= 25

    c.setFont("Helvetica", 12)
    for item in carrito:
        subtotal = item["precio"] * item["cantidad"]
        c.drawString(55, y, item["nombre"])
        c.drawString(260, y, str(item["cantidad"]))
        c.drawString(350, y, formato_pesos(item["precio"]))
        c.drawString(450, y, formato_pesos(subtotal))
        y -= 20

    # --- Total ---
    y -= 10
    c.line(50, y, 550, y)
    y -= 20
    c.setFont("Helvetica-Bold", 12)
    c.drawString(350, y, f"Total: {formato_pesos(total_final)}")

    if descuento > 0:
        y -= 15
        c.drawString(50, y, f"Descuento aplicado: {descuento:.0f}%")

    y -= 20
    c.setFont("Helvetica", 12)
    c.drawString(50, y, f"Forma de pago: {forma}")
    if recargo > 0:
        y -= 15
        c.drawString(50, y, f"Recargo aplicado: {recargo:.0f}%")

    if cuotas > 1:
        y -= 15
        c.drawString(50, y, f"Crédito: {cuotas} cuotas de {formato_pesos(valor_cuota)}")
        y -= 15
        c.drawString(50, y, f"Total financiado: {formato_pesos(total_final)}")

    # --- Pie ---
    y -= 50
    c.setFont("Helvetica-Oblique", 10)
    c.setFillColor(colors.grey)
    c.drawString(50, y, "Gracias por su compra.")

    c.save()


# --- Formulario de venta ---
def mostrar_formulario_venta(root, carrito, conectar):
    ventana = tk.Toplevel()
    ventana.title("Formulario de Venta")
    ventana.geometry("700x800")
    ventana.configure(bg="#f7f7f7")

    valor_cuota_var = tk.DoubleVar(value=0.0)

    # ----------- CLIENTE -----------
    frame_cliente = tk.LabelFrame(ventana, text="Datos del Cliente",
                                  bg="#f7f7f7", font=("Helvetica", 12, "bold"))
    frame_cliente.pack(fill="x", padx=20, pady=10)

    tk.Label(frame_cliente, text="Nombre:", bg="#f7f7f7").grid(row=0, column=0, sticky="w")
    entry_nombre = tk.Entry(frame_cliente, width=30)
    entry_nombre.grid(row=0, column=1, padx=10, pady=5)

    tk.Label(frame_cliente, text="Email:", bg="#f7f7f7").grid(row=1, column=0, sticky="w")
    entry_email = tk.Entry(frame_cliente, width=30)
    entry_email.grid(row=1, column=1, padx=10, pady=5)

    tk.Label(frame_cliente, text="Teléfono:", bg="#f7f7f7").grid(row=2, column=0, sticky="w")
    entry_telefono = tk.Entry(frame_cliente, width=30)
    entry_telefono.grid(row=2, column=1, padx=10, pady=5)

    # ----------- VENDEDOR -----------
    frame_vendedor = tk.LabelFrame(ventana, text="Vendedor", bg="#f7f7f7",
                               font=("Helvetica", 12, "bold"))
    frame_vendedor.pack(fill="x", padx=20, pady=10)

    tk.Label(frame_vendedor, text="Seleccionar vendedor:", bg="#f7f7f7").grid(row=0, column=0, sticky="w")

    # ======== CARGAR VENDEDORES DESDE LA BD ==========
    try:
        conexion_temp = conectar()
        cursor_temp = conexion_temp.cursor()
        cursor_temp.execute("SELECT nombre FROM vendedores")
        vendedores_bd = [fila[0] for fila in cursor_temp.fetchall()]
        conexion_temp.close()
    except:
        vendedores_bd = ["Sin vendedores"]

    if not vendedores_bd:
        vendedores_bd = ["Sin vendedores"]

    combo_vendedor = ttk.Combobox(frame_vendedor, values=vendedores_bd, width=27)
    combo_vendedor.grid(row=0, column=1, padx=10, pady=5)
    combo_vendedor.current(0)

    # ----------- FORMA DE PAGO -----------
    frame_pago = tk.LabelFrame(ventana, text="Forma de Pago", bg="#f7f7f7",
                               font=("Helvetica", 12, "bold"))
    frame_pago.pack(fill="x", padx=20, pady=10)

    tk.Label(frame_pago, text="Método:", bg="#f7f7f7").grid(row=0, column=0, sticky="w")
    combo_pago = ttk.Combobox(frame_pago, values=["Efectivo", "Débito", "Crédito"], width=20)
    combo_pago.grid(row=0, column=1, padx=10, pady=5)
    combo_pago.current(0)

    tk.Label(frame_pago, text="Descuento (%):", bg="#f7f7f7").grid(row=1, column=0, sticky="w")
    entry_descuento = tk.Entry(frame_pago, width=10)
    entry_descuento.grid(row=1, column=1, padx=5, pady=5)
    entry_descuento.insert(0, "10")  # descuento efectivo inicial

    # ----------- TARJETA -----------
    frame_tarjeta = tk.LabelFrame(ventana, text="Datos de Tarjeta",
                                  bg="#fff4e6", font=("Helvetica", 12, "bold"))
    frame_tarjeta.pack(fill="x", padx=20, pady=10)
    frame_tarjeta.pack_forget()

    tk.Label(frame_tarjeta, text="N° Tarjeta:", bg="#fff4e6").grid(row=0, column=0, sticky="w")
    entry_tarjeta = tk.Entry(frame_tarjeta, width=25)
    entry_tarjeta.grid(row=0, column=1, padx=5, pady=5)

    # ----------- CUOTAS / FINANCIAMIENTO -----------
    frame_cuotas = tk.LabelFrame(ventana, text="Cuotas / Financiamiento",
                                 bg="#e9f7ff", font=("Helvetica", 12, "bold"))
    frame_cuotas.pack(fill="x", padx=20, pady=10)

    tk.Label(frame_cuotas, text="Cuotas:", bg="#e9f7ff").grid(row=0, column=0, sticky="w")
    entry_cuotas = tk.Entry(frame_cuotas, width=10)
    entry_cuotas.grid(row=0, column=1, padx=5, pady=5)
    entry_cuotas.insert(0, "1")

    tk.Label(frame_cuotas, text="Recargo (%):", bg="#e9f7ff").grid(row=1, column=0, sticky="w")
    entry_recargo = tk.Entry(frame_cuotas, width=10)
    entry_recargo.grid(row=1, column=1, padx=5, pady=5)
    entry_recargo.insert(0, "5")   # recargo inicial

    tk.Label(frame_cuotas, text="Valor por cuota:", bg="#e9f7ff").grid(row=2, column=0, sticky="w")
    label_valor_cuota = tk.Label(frame_cuotas, text="$0", bg="#e9f7ff")
    label_valor_cuota.grid(row=2, column=1, sticky="w")

    frame_cuotas.pack_forget()

    # ----------- FUNCIONES DINÁMICAS -----------
    def actualizar_tarjeta(*args):
        if combo_pago.get() == "Crédito":
            frame_tarjeta.pack(fill="x", padx=20, pady=10)
            frame_cuotas.pack(fill="x", padx=20, pady=10)
        else:
            frame_tarjeta.pack_forget()
            frame_cuotas.pack_forget()
        actualizar_cuotas_y_recargo()

    def actualizar_cuotas_y_recargo(*args):
        try:
            cuotas = int(entry_cuotas.get())
        except:
            cuotas = 1

        if cuotas < 1:
            cuotas = 1

        # TOTAL SIN DESCUENTO NI RECARGO
        total_base = sum(item["precio"] * item["cantidad"] for item in carrito)

        # ----- SI ES CRÉDITO (APLICA RECARGO SOBRE EL TOTAL) -----
        if combo_pago.get() == "Crédito":
            try:
                recargo_total = float(entry_recargo.get())
            except:
                recargo_total = 0

            # Recargo aplicado una sola vez al total
            total_final = total_base * (1 + recargo_total / 100)

            # Ahora se divide en cuotas
            valor_cuota = total_final / cuotas
            valor_cuota_var.set(valor_cuota)

            label_valor_cuota.config(
                text=f"Total c/recargo: ${total_final:,.2f} | {cuotas} cuotas de ${valor_cuota:,.2f}".replace(",", ".")
            )

        # ----- SI ES EFECTIVO/DÉBITO (DESCUENTO) -----
        else:
            try:
                descuento = float(entry_descuento.get())
            except:
                descuento = 0

            total_final = total_base * (1 - descuento / 100)

            label_valor_cuota.config(
                text=f"Total final: ${total_final:,.2f}".replace(",", ".")
            )

    combo_pago.bind("<<ComboboxSelected>>", actualizar_tarjeta)
    entry_cuotas.bind("<KeyRelease>", actualizar_cuotas_y_recargo)
    entry_recargo.bind("<KeyRelease>", actualizar_cuotas_y_recargo)
    entry_descuento.bind("<KeyRelease>", actualizar_cuotas_y_recargo)

    # ----------- GENERAR FACTURA -----------
    def generar_factura():
        nombre = entry_nombre.get()
        email = entry_email.get()
        telefono = entry_telefono.get()

        try:
            cuotas = int(entry_cuotas.get())
        except:
            cuotas = 1

        try:
            descuento = float(entry_descuento.get())
        except:
            descuento = 0

        # calcular valores finales y recargo/valor_cuota a pasar a la funcion registrar
        total_base = sum(item["precio"] * item["cantidad"] for item in carrito)

        if combo_pago.get() == "Crédito":
            try:
                recargo_val = float(entry_recargo.get())
            except:
                recargo_val = 0.0
            total_final = total_base * (1 + recargo_val / 100)
            valor_cuota_calc = total_final / cuotas if cuotas > 0 else total_final
        else:
            recargo_val = 0.0
            total_final = total_base * (1 - descuento / 100)
            valor_cuota_calc = total_final / cuotas if cuotas > 0 else total_final

        cliente_info = {
            "nombre": nombre,
            "email": email,
            "telefono": telefono
        }

        # llamar a la función que guarda y genera la factura enviando recargo y valor_cuota calculados
        registrar_venta_y_factura(
              carrito, conectar,
              cliente_info=cliente_info,
              forma_pago=combo_pago.get(),
              cuotas=cuotas,
              vendedor=combo_vendedor.get(),
              descuento=descuento,
              valor_cuota=valor_cuota_calc,
              recargo=recargo_val
        )

        ventana.destroy()

    btn_factura = tk.Button(
        ventana,
        text="Generar Factura",
        bg="#4CAF50",
        fg="white",
        font=("Helvetica", 14, "bold"),
        command=generar_factura
    )
    btn_factura.pack(pady=20)
