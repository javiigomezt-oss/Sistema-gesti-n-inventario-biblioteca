'''
existe_producto(productos, id_)
validar_precio(precio) (precio > 0)
validar_stock(stock) (stock >= 0)
validar_nombre(nombre) (no vacío y largo mínimo)
validar_id_formato(id_) (ej: empieza con “P” y números)
puede_descontar_stock(producto, cantidad) (no dejar stock negativo)
'''
def existe_producto(productos, id_):
    """
    Verifica si un producto existe dentro del diccionario de productos.

    Parámetros:
    productos (dict): Diccionario que contiene los productos registrados.
    id_ (str): Identificador del producto a buscar.

    Retorna:
    bool: True si el producto existe, False en caso contrario.
    """
    return id_ in productos


def validar_precio(precio):
    """
    Valida que el precio ingresado sea un número válido y mayor a cero.

    Parámetros:
    ----------
    precio : int o float
        Valor que representa el precio a validar.

    Retorna:
    -------
    bool
        True si el precio es un número (entero o decimal) y es mayor que cero.
        False en caso contrario.
    """
    return  isinstance(precio, (int, float)) and precio > 0 > 0           


def validar_stock_libro(stock):
    """
    Valida que el stock de un libro sea un número entero válido y no negativo.

    Parámetros:
    ----------
    stock : int
        Cantidad de unidades disponibles del libro.

    Retorna:
    -------
    bool
        True si el stock es un entero mayor o igual a cero.
        False si el valor no es entero o es negativo.
    """
    return isinstance(stock, int) and stock >= 0


def validar_nombre(nombre):
    """
    Valida que un nombre sea una cadena de texto no vacía.

    La función comprueba que el valor recibido sea de tipo string
    y que, al eliminar espacios en blanco, contenga al menos
    un carácter válido.

    Parámetros:
    ----------
    nombre : str
        Texto a validar (por ejemplo, nombre de autor, título o género).

    Retorna:
    -------
    bool
        True si el nombre es un string no vacío.
        False si no es string o está vacío.
    """
    return isinstance(nombre, str) and len(nombre.strip()) > 0


def validar_id_formato(id_):
    """
    Valida que un ID tenga un formato correcto.

    El formato válido debe cumplir:
    - Ser una cadena de texto (str)
    - Tener al menos 2 caracteres
    - Comenzar con una letra
    - Continuar con uno o más dígitos numéricos

    Ejemplos válidos:
    - "B001"
    - "L10"
    - "A5"

    Ejemplos inválidos:
    - "001"
    - "BB12"
    - "B0A"
    - 123

    Parámetros:
    ----------
    id_ : str
        Identificador del libro o producto a validar.

    Retorna:
    -------
    bool
        True si el ID cumple el formato.
        False en caso contrario.
    """
    return (
isinstance(id_, str) 
and len(id_) >= 2 
and id_[0].isalpha() 
and id_[1:].isdigit()   
    )     


def puede_descontar_stock(producto, cantidad):
    """
    Verifica si es posible descontar una cantidad del stock de un producto
    sin que el stock quede negativo.

    Se utiliza principalmente antes de realizar una venta o descuento
    de stock para asegurar que haya unidades suficientes disponibles.

    Parámetros:
    ----------
    producto : dict
        Diccionario que representa el producto o libro.
        Debe contener la clave "stock" con un valor numérico entero.

    cantidad : int
        Cantidad que se desea descontar del stock.

    Retorna:
    -------
    bool
        True si el stock es suficiente para descontar la cantidad.
        False si el stock resultante sería negativo.
    """
    return producto["stock"] - cantidad >= 0


def puede_vender_libro(libro, cantidad):
    """
    Verifica si es posible realizar la venta de una cantidad determinada
    de un libro sin que el stock quede negativo.

    Esta función se utiliza como validación previa a una venta,
    asegurando que exista stock suficiente disponible.

    Parámetros:
    ----------
    libro : dict
        Diccionario que representa un libro de la biblioteca.
        Debe contener la clave "stock" con un valor entero.

    cantidad : int
        Cantidad de ejemplares que se desea vender.

    Retorna:
    -------
    bool
        True si hay stock suficiente para realizar la venta.
        False si la cantidad solicitada supera el stock disponible.
    """
    return libro["stock"] - cantidad >= 0   


def validar_cantidad_venta(cantidad):
    """
    Valida que la cantidad ingresada para una venta sea correcta.

    La función verifica que la cantidad:
    - Sea un número entero
    - Sea mayor que cero

    Se utiliza para evitar ventas con cantidades inválidas
    como valores negativos, cero o datos no numéricos.

    Parámetros:
    ----------
    cantidad : int
        Cantidad de libros que el usuario desea vender.

    Retorna:
    -------
    bool
        True si la cantidad es un entero positivo.
        False si no cumple las condiciones.
    """
    return isinstance(cantidad, int) and cantidad > 0   
