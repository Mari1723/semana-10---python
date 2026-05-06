from Numero_modelo import Numero
from Vista_formulario import Vista_formulario

class Controlador:
    def __init__(self, root):
        self.obj_modelo = Numero()
        self.obj_vista = Vista_formulario(root)
        self.obj_vista.boton_validar.config(command=self.logica_boton)
    def logica_boton(self):
        try:
            valor_escrito = self.obj_vista.obtener_valor()
            numero_entero = int(valor_escrito)
            resultado = self.obj_modelo.validar_numero(numero_entero)
            
            self.obj_vista.mostrar_mensaje(resultado)
            
        except ValueError:
            self.obj_vista.mostrar_mensaje("Error: Por favor ingresa un numero valido y real :v.")