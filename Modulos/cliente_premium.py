#cliente premium hereda de cliente, y aparte tiene 15% de descuento
from Modulos.cliente import Cliente

class ClientePremium(Cliente):

    def calcular_descuento(self, total):
        descuento = total * 0.15
        return total - descuento