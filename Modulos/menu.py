#Creacion de mi menu para el sistema de biblioteca
#Le pido eleccion de opcion al usuario
#Imprimir mensajes
#Crear menu para dar opciones al usuario 

#Se agregan modulos y paquetes propios del proyecto
from Modulos.Functions import funciones as fu
from Modulos.libro import Libro
from Modulos.cliente_regular import ClienteRegular
from Modulos.cliente_premium import ClientePremium
from Modulos.cliente_corporativo import ClienteCorporativo


def mostrar_menu():
    print("\n" + "=" * 40)
    print("\nMENU BIBLIOTECA")
    print("=" * 40)
    print("1) Mostrar libros")
    print("2) Buscar libros por genero")
    print("3) Agregar nuevo libro ") 
    print("4) Eliminar un libro por su ID")
    print("5) Vender libro")
    print("6) Stock Insuficiente")
    print("7) Salir")
    print("=" * 40)

def ejecutar_menu(gestor):
    while True:
        mostrar_menu()
        opcion = fu.leer_int("Elige una opción: ", minimo=0, maximo=6)
        print("\n")

        if opcion == 1:
            gestor.mostrar_libros()

        elif opcion == 2:
            genero = input("Genero: ")
            gestor.buscar_por_genero(genero)

        elif opcion == 3:
            id_libro = input("ID: ")
            titulo = input("Titulo: ")
            autor = input("Autor: ")
            anio = int(input("Año: "))
            genero = input("Genero: ")
            stock = int(input("Stock: "))

            libro = Libro(id_libro, titulo, autor, anio, genero, stock)
            gestor.agregar_libro(libro)

        elif opcion == 4:
            id_libro = input("ID libro: ")
            gestor.eliminar_libro(id_libro)

        elif opcion == 5:
            id_libro = input("ID libro: ")
            cantidad = int(input("Cantidad: "))

            print("Tipo de cliente")
            print("1) Regular")
            print("2) Premium")

            tipo = input("Seleccione tipo: ")
            if tipo == "1":
                nombre = input("Nombre cliente: ")
                cliente = ClienteRegular("C001", nombre)

            elif tipo == "2":
                nombre = input("Nombre cliente: ")
                cliente = ClientePremium("C002", nombre)

            elif tipo == "3":
                nombre = input("Nombre cliente: ")
                cliente = ClienteCorporativo("C003", nombre)

            gestor.vender_libro(id_libro, cantidad, cliente)
        
        elif opcion == 6:
            gestor.libros_stock_bajo()

        elif opcion == 7:
            print("\nGracias por elegir la Biblioteca 💕")
            print("Tu próxima historia comienza aquí... 📚✨\n")
            break

        fu.pausa()
        fu.limpiar_consola()


