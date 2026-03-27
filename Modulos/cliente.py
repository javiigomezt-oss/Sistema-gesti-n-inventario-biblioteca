#creo la clase cliente, de este vamos a heredar 
class Cliente:

    def __init__(self, id_cliente, nombre):
        self.id_cliente = id_cliente
        self.nombre = nombre


    def calcular_descuento(self, total):
        return total


    def __str__(self):
        return f"Cliente: {self.nombre} (ID: {self.id_cliente})"