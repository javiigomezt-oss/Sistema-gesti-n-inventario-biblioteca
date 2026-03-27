import json
import os

#con esto compruebo que archivo exista
def cargar_libros():

    if not os.path.exists("data/libros.json"):
        return {}

    with open("data/libros.json", "r", encoding="utf-8") as archivo:
        return json.load(archivo) #lo devuelve a la lista 

#con esto guardo el libro 
def guardar_libros(libros):
    datos = []
    for libro in libros:
        datos.append({
            "id_libro": libro.id_libro,
            "titulo": libro.titulo,
            "autor": libro.autor,
            "anio": libro.anio,
            "genero": libro.genero,
            "stock": libro.stock,
            "precio": libro.precio
        })

    with open("data/libros.json", "w", encoding="utf-8") as archivo:
        json.dump(libros, archivo, indent=4, ensure_ascii=False)

'''
con open: abro archivo,
con w:modo escritura,
json.dump: guardo los datos
indent: es el formato
'''