#creamos a cliente regular hereda de cliente, pero no tiene descuento
from Modulos.cliente import Cliente

class ClienteRegular(Cliente):

    def calcular_descuento(self, total):
        return total