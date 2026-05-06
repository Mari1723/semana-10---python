import tkinter as tk
from tkinter import messagebox

class Vista_formulario:
    def __init__(self, root):
        self.root = root
        self.root.title("Formulario de Numeros")
        self.root.geometry("300x200")
        self.label = tk.Label(root, text="Escriba un número entero:", font=("Arial", 10))
        self.label.pack(pady=10)
        self.campo_dato_numero = tk.Entry(root)
        self.campo_dato_numero.pack(pady=5)
        self.boton_validar = tk.Button(root, text="Verificar :D", bg="lightblue")
        self.boton_validar.pack(pady=20)
    def obtener_valor(self):
        return self.campo_dato_numero.get()
    def mostrar_mensaje(self, texto):
        messagebox.showinfo("Resultadoooo :p", texto)