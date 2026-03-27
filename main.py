# from Modulos.libro import Libro
# from Modulos.gestor_biblioteca import GestorBiblioteca
# gestor = GestorBiblioteca()

# libro1 = Libro("B001","1984","George Orwell",1949,"Ciencia Ficcion",7)
# libro2 = Libro("B002","La ladrona de libros","Markus Zusak",2005,"Ficcion",6)

# gestor.agregar_libro(libro1)
# gestor.agregar_libro(libro2)

# gestor.mostrar_libros()

# gestor.vender_libro("B001",2)

# gestor.mostrar_libros()

# libro1 = Libro("B001","1984","George Orwell",1949,"Ciencia Ficcion",7)

# print(libro1)
# libro1.mostrar_info()

from Modulos.menu import ejecutar_menu
from Modulos.persistencia import cargar_libros
from Modulos.gestor_biblioteca import GestorBiblioteca


def main():

    datos = cargar_libros()

    gestor = GestorBiblioteca()

    gestor.cargar_desde_dict(datos)

    ejecutar_menu(gestor)


if __name__ == "__main__":
    main()