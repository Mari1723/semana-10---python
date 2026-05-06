import tkinter as tk
from Controlador import Controlador

class Principal:
    @staticmethod
    def main():
        root = tk.Tk()
        app = Controlador(root)
        root.mainloop()

if __name__ == "__main__":
    Principal.main()