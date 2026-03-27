#creo las clases, que despues me va a servir para heredar
class Libro:

    def __init__(self, id_libro, titulo, autor, anio, genero, stock, precio):
        self.id_libro = id_libro
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.genero = genero
        self.stock = stock
        self.precio = precio


    def mostrar_info(self):
        print(f"ID: {self.id_libro}")
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Año: {self.anio}")
        print(f"Género: {self.genero}")
        print(f"Stock: {self.stock}")
        print(f"Precio: {self.precio}")


    def vender(self, cantidad):
        if cantidad <= self.stock:
            total = cantidad * self.precio
            self.stock -= cantidad

            print("Venta realizada")
            print(f"Total a pagar: ${total}")
            print(f"Stock restante: {self.stock}")

        else:
            print("Stock insuficiente")


    def __str__(self):
        return f"{self.id_libro} | {self.titulo} | {self.autor} | Stock: {self.stock} | Precio: {self.precio}"