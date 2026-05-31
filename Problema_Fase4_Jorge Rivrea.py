# -------------------------------------------------------
# Nombre : Jorge Eduardo Rivera Castro
# Grupo: 538
# Programa: Ingenieria Electroníca
# Codigo Fuente: Autoria propia
#--------------------------------------------------------
#  Solución Problema 4 - Videoteca Digital
# Curso: Fundamentos de Programacion - Codigo 213022
# -------------------------------------------------------

def contar_titulos_filtrados(videoteca, umbral_calificacion, anio_limite):
    """
    Función para contar títulos que cumplen con los criterios.
    """
    contador = 0
    for pelicula in videoteca:
        if pelicula[2] >= umbral_calificacion and pelicula[1] >= anio_limite:
            contador += 1
    return contador

# 1. Datos Iniciales
videoteca_datos = [
    ["Inception", 2010, 8.8, "Ciencia Ficción"],
    ["The Dark Knight", 2008, 9.0, "Acción"],
    ["Interstellar", 2014, 8.6, "Ciencia Ficción"],
    ["Parasite", 2019, 8.5, "Drama"],
    ["The Matrix", 1999, 8.7, "Ciencia Ficción"],
    ["Avengers: Endgame", 2019, 8.4, "Acción"],
    ["Dune", 2021, 8.2, "Ciencia Ficción"]
]

# 2. Imprimir la matriz primero
print("--- Videoteca Actual ---")
print(f"{'Título':<20} | {'Año':<6} | {'Calif.':<6} | {'Género'}")
print("-" * 50)
for p in videoteca_datos:
    print(f"{p[0]:<20} | {p[1]:<6} | {p[2]:<6} | {p[3]}")

print("-" * 50)

# 3. Solicitar datos al usuario
# Usamos float y int para convertir la entrada de texto a números
try:
    umbral_input = float(input("Ingrese la calificación mínima deseada (ej. 8.5): "))
    anio_input = int(input("Ingrese el año límite de lanzamiento (ej. 2010): "))

    # 4. Procesamiento
    resultado = contar_titulos_filtrados(videoteca_datos, umbral_input, anio_input)

    # 5. Salida del sistema
    print("\n--- Resultados ---")
    print(f"Criterios aplicados: Calificación >= {umbral_input} y Año >= {anio_input}")
    print(f"Total de títulos encontrados: {resultado}")

except ValueError:
    print("Error: Por favor, ingrese valores numéricos válidos.")