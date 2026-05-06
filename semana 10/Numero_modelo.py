class Numero:
    def __init__(self):
        self.__dato_numero = 0

    def validar_numero(self, n):
        paridad = "Par" if n % 2 == 0 else "Impar"
        
        if n > 0:
            tipo = "Positivo"
        elif n < 0:
            tipo = "Negativo"
        else:
            tipo = "Neutro"
            
        return f"El número {n} es {paridad} y es {tipo}."