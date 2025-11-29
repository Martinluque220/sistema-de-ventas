# main.py
import tkinter as tk
from tkinter import simpledialog, messagebox
from panel import iniciar_panel

CONTRASEÑA_GLOBAL = "1234"

root = tk.Tk()
root.withdraw()  # Oculta la ventana principal

def verificar_contraseña():
    if not root.winfo_exists():  # Si la ventana fue cerrada, salimos
        return

    pwd = simpledialog.askstring("Login", "Ingresá la contraseña:", show="*", parent=root)
    if pwd is None:  # Si el usuario presiona "Cancelar"
        root.destroy()
        return

    if pwd == CONTRASEÑA_GLOBAL:
        root.destroy()
        iniciar_panel()
    else:
        messagebox.showerror("Error", "Contraseña incorrecta", parent=root)
        root.after(100, verificar_contraseña)  # Vuelve a pedir contraseña

verificar_contraseña()
root.mainloop()
