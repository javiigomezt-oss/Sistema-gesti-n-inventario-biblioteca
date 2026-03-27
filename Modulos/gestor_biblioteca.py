from Modulos.libro import Libro
from Modulos.persistencia import guardar_libros
from Modulos.persistencia import cargar_libros
from Modulos.cliente_regular import ClienteRegular
from Modulos.cliente_premium import ClientePremium
from Modulos.cliente_corporativo import ClienteCorporativo


#mi clase controla todo    
class GestorBiblioteca:

    def __init__(self):
        self.libros = cargar_libros()    #guardo todos los libros del sistema

#para cargar desde dict y lo pueda leer JSON
    def cargar_desde_dict(self, datos):
        for info in datos:
            libro = Libro(
                info["id_libro"],
                info["titulo"],
                info["autor"],
                info["anio"],
                info["genero"],
                info["stock"],
                info["precio"]
            )

            self.libros.append(libro)

#mostrar los libros 
    def mostrar_libros(self):

        if not self.libros:
            print("No hay libros registrados")
            return

        for codigo, libro in self.libros.items():

            print(f"""
                        Código: {codigo}
                        Título: {libro["titulo"]}
                        Autor: {libro["autor"]}
                        Año: {libro["anio"]}
                        Género: {libro["genero"]}
                        Stock: {libro["stock"]}
                        Precio: ${libro["precio"]}
                        """)


#agrego un libro 
    def agregar_libro(self, libro):
        self.libros.append(libro)
        guardar_libros(libro)
        
        print("Libro agregado correctamente")

#busco por genero
    def buscar_por_genero(self, genero):
        encontrados = []

        for libro in self.libros:
            if genero.lower() in libro.genero.lower():
                encontrados.append(libro)

        if not encontrados:
            print("No se encontraron libros de ese género")
            return

        for libro in encontrados:
            print(libro)

#lo busca x ID y lo elimina
    def eliminar_libro(self, id_libro):
        for libro in self.libros:
            if libro.id_libro == id_libro:
                self.libros.remove(libro)
                guardar_libros(libro)
                print("Libro eliminado correctamente")
                return
        
        print("Libro no encontrado")

#lo busca por ID y lo descuenta del stock
    def vender_libro(self, id_libro, cantidad, tipo_cliente):
        for libro in self.libros:
            if libro.id_libro == id_libro:
                total = libro.vender(cantidad)
                
                if total is None:
                    return
                
                if tipo_cliente == 1:
                    cliente = ClienteRegular("C001", "Cliente regular")
                
                elif tipo_cliente == 2:
                    cliente = ClientePremium("C002", "Cliente premium")

                elif tipo_cliente == 3:
                    cliente = ClienteCorporativo("C003", "Cliente corporativo")

                else:
                    print("Tipo de cliente invalido")
                    
                    guardar_libros(self.libros)

                total_final = cliente.calcular_descuento(total)

                print("\nVenta realizada")
                print(f"Cliente:{cliente.nombre}")
                print(f"Libro: {libro.titulo}")
                print(f"Total sin descuento: ${total}")
                print(f"Total final: ${total_final}")

                return
        print("Libro no encontrado")

    def libros_stock_bajo(self):
        print("\n⚠ Libros con stock menor a 5\n")
        encontrados = False
        for libro in self.libros:
            if libro.stock < 5:
                print(libro)
                encontrados = True

        if not encontrados:
            print("Todos los libros tienen stock suficiente")