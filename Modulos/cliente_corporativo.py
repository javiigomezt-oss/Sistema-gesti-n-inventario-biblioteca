#hereda de cliente, y tiene 20% de descuento
from Modulos.cliente import Cliente

class ClienteCorporativo(Cliente):

    def calcular_descuento(self, total):
        descuento = total * 0.20
        return total - descuento