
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