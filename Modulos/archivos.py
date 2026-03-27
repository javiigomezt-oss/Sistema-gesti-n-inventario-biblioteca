import csv
from datetime import datetime



# GUARDO LIBROS EN CSV , en un archivo excel
def guardar_csv(libros):
#abro archivo, lo escribe w, utf-8 (usar caracteres especiales)
#con el with open lo cierro automaticamente
    with open("datos/libros.csv", "w", newline="", encoding="utf-8") as archivo:
        writer = csv.writer(archivo) #permite que escriba en este formato csv

        # Encabezados
        writer.writerow(["id_libro", "titulo", "autor", "anio", "genero", "stock", "precio"])
        # Datos
        for libro in libros:
            #cada libro es una fila
            writer.writerow([
                libro.id_libro,
                libro.titulo,
                libro.autor,
                libro.anio,
                libro.genero,
                libro.stock,
                libro.precio
            ])



# GENERAR REPORTE TXT, es el resumen del sistema
def generar_reporte(libros):
    total_libros = len(libros)
    stock_bajo = sum(1 for libro in libros if libro.stock < 5)
#creo el archivo
    with open("reportes/resumen.txt", "w", encoding="utf-8") as archivo:
        archivo.write("REPORTE BIBLIOTECA\n")
        archivo.write("=" * 30 + "\n")
        archivo.write(f"Total de libros: {total_libros}\n")
        archivo.write(f"Libros con stock bajo (<5): {stock_bajo}\n")



#  REGISTRO DE LOGS, es el historial 
def escribir_log(mensaje):
#datatime, es la fecha con la hora
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#abro archivo, con a agrega, y no borra lo ya agregado
    with open("logs/app.log", "a", encoding="utf-8") as archivo:
        archivo.write(f"[{fecha}] {mensaje}\n")