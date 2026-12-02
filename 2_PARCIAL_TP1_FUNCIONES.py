

# ꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖ TP 1 ꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖ


import random

# ==============================================================================
# FUNCIONES DE VALIDACIÓN
# ==============================================================================

def validar_entero_rango(mensaje: str, minimo: int, maximo: int) -> int:
    """
    Solicita un número entero al usuario y valida que se encuentre dentro de un rango [minimo, maximo].
    """
    entrada = input(mensaje)
    while not entrada.isdigit() or not (minimo <= int(entrada) <= maximo):
        print(f"Error: Debe ingresar un número entero entre {minimo} y {maximo}.")
        entrada = input(mensaje)
    return int(entrada)


def validar_nombre(mensaje: str) -> str:
    """
    Solicita y valida que el nombre del estudiante no esté vacío y contenga solo letras y espacios.
    """
    nombre = input(mensaje).strip()
    while len(nombre) == 0 or not nombre.replace(" ", "").isalpha():
        print("Error: El nombre no puede estar vacío y solo debe contener letras.")
        nombre = input(mensaje).strip()
    return nombre.title()


def validar_genero(mensaje: str) -> str:
    """
    Solicita y valida que el género sea 'F', 'M' o 'X'.
    """
    generos_validos = ["F", "M", "X"]
    genero = input(mensaje).strip().upper()
    while genero not in generos_validos:
        print("Error: El género debe ser 'F', 'M' o 'X'.")
        genero = input(mensaje).strip().upper()
    return genero


def validar_legajo(mensaje: str, lista_legajos: list) -> int:
    """
    Solicita y valida que el legajo sea un entero de 5 cifras (10000 a 99999) y que no esté repetido.
    """
    while True:
        entrada = input(mensaje).strip()
        if entrada.isdigit() and 10000 <= int(entrada) <= 99999:
            legajo = int(entrada)
            if legajo not in lista_legajos:
                return legajo
            else:
                print("Error: Ese número de legajo ya fue ingresado.")
        else:
            print("Error: El legajo debe ser un número entero de 5 cifras (10000 - 99999).")


def validar_calificacion(mensaje: str) -> int:
    """
    Solicita y valida que la calificación sea un entero entre 1 y 10.
    """
    return validar_entero_rango(mensaje, 1, 10)


# ==============================================================================
# PUNTO 1: CARGA DE DATOS MANUAL O HARCODEADA
# ==============================================================================

def cargar_datos(matriz: list, nombres: list, generos: list, legajos: list, cant_estudiantes: int = 30, cant_materias: int = 5) -> None:
    """
    Carga los datos de los estudiantes en las listas paralelas y en la matriz de calificaciones.
    Permite elegir entre carga manual o carga automática (hardcodeada) para pruebas.
    """
    # Se limpian las estructuras por si se vuelve a ejecutar la opción de carga manual
    matriz.clear()
    nombres.clear()
    generos.clear()
    legajos.clear()

    print("\n--- MODO DE CARGA DE DATOS ---")
    print("1 - Carga automática de prueba (30 estudiantes predefinidos)")
    print("2 - Carga manual por teclado")
    modo = validar_entero_rango("Seleccione el modo de carga (1 o 2): ", 1, 2)

    if modo == 1:
        # Datos hardcodeados para los 30 estudiantes (Nota 0)
        nombres_base = [
            "Sofia Avalos", "Luis Perez", "Carla Diaz", "Juan Sosa", "Maria Ruiz",
            "Pedro Silva", "Lucia Paz", "Diego Vera", "Analía Luna", "Mateo Rios",
            "Elena Cruz", "Lucas Mora", "Paula Ortiz", "Tomas Vega", "Clarivel Soto",
            "Bruno Gillespi", "Valentina Rey", "Nicolas Roemmersen", "Camila Fernandez", "Julian Martinez",
            "Martina Solemare", "Franco Luz", "Renata Pazzaretti", "Gaston Noell", "Bianca Tinnor",
            "Agustin Leonidas", "Micaela Polansky", "Facundo Barenstein", "Julieta Surrail", "Ramiro Beltran"
        ]
        generos_base = ["F", "M", "X"]

        for i in range(cant_estudiantes):
            nombres.append(nombres_base[i])
            generos.append(generos_base[i % 3])
            legajos.append(10001 + i)
            fila_notas = []
            for j in range(cant_materias):
                # Generamos notas entre 1 y 10
                nota = ((i * 3 + j * 7) % 10) + 1
                fila_notas.append(nota)
            matriz.append(fila_notas)
        print(f"\nSe cargaron exitosamente los {cant_estudiantes} estudiantes de prueba.")

    else:
        for i in range(cant_estudiantes):
            print(f"\n--- Cargando Estudiante {i + 1} de {cant_estudiantes} ---")
            nombre = validar_nombre("Ingrese nombre: ")
            genero = validar_genero("Ingrese género (F / M / X): ")
            legajo = validar_legajo("Ingrese legajo (5 cifras): ", legajos)

            fila_notas = []
            for j in range(cant_materias):
                nota = validar_calificacion(f"Ingrese calificación para MATERIA_{j + 1} (1-10): ")
                fila_notas.append(nota)

            nombres.append(nombre)
            generos.append(genero)
            legajos.append(legajo)
            matriz.append(fila_notas)
        print("\nCarga manual completada con éxito.")


# ==============================================================================
# PUNTO 2: MOSTRAR UNO Y MOSTRAR TODOS
# ==============================================================================

def mostrar_un_estudiante(indice: int, matriz: list, nombres: list, generos: list, legajos: list, promedios: list = None) -> None:
    """
    Muestra los datos completos de un único estudiante ubicado en la posición 'indice'.
    Si la lista 'promedios' está cargada, también muestra su promedio.
    """
    notas_str = " | ".join([f"M{j+1}:{matriz[indice][j]:2d}" for j in range(len(matriz[indice]))])
    linea = f"Legajo: {legajos[indice]} | Nombre: {nombres[indice]:<15} | Género: {generos[indice]} | Notas: [{notas_str}]"
    
    if promedios is not None and len(promedios) == len(nombres):
        linea += f" | Promedio: {promedios[indice]:.2f}"
    
    print(linea)


def mostrar_todos_estudiantes(matriz: list, nombres: list, generos: list, legajos: list, promedios: list = None) -> None:
    """
    Recorre las listas paralelas y muestra todos los estudiantes llamando a 'mostrar_un_estudiante'.
    """
    print("\n" + "=" * 95)
    print("LISTADO COMPLETO DE ESTUDIANTES")
    print("=" * 95)
    for i in range(len(nombres)):
        mostrar_un_estudiante(i, matriz, nombres, generos, legajos, promedios)
    print("=" * 95)


# ==============================================================================
# PUNTO 3: CALCULAR PROMEDIO DE CADA ESTUDIANTE
# ==============================================================================

def calcular_promedio_fila(lista_notas: list) -> float:
    """
    Calcula y retorna el promedio aritmético de una lista de calificaciones.
    """
    suma = 0
    for nota in lista_notas:
        suma += nota
    return suma / len(lista_notas)


def generar_lista_promedios(matriz: list) -> list:
    """
    Recorre la matriz de calificaciones y retorna una nueva lista con el promedio de cada estudiante.
    """
    promedios = []
    for fila in matriz:
        prom = calcular_promedio_fila(fila)
        promedios.append(prom)
    return promedios


# ==============================================================================
# PUNTO 4: ORDENAR ESTUDIANTES POR PROMEDIO (ASC o DESC)
# ==============================================================================

def ordenar_estudiantes_por_promedio(matriz: list, nombres: list, generos: list, legajos: list, promedios: list, orden: str = "DESC") -> None:
    """
    Ordena las listas paralelas y la matriz según el promedio de los estudiantes utilizando
    el método de burbujeo (Bubble Sort).
    Parámetro 'orden': "ASC" para ascendente, "DESC" para descendente.
    """
    n = len(promedios)
    orden = orden.upper()

    for i in range(n - 1):
        for j in range(n - 1 - i):
            condicion = False
            if orden == "DESC":
                condicion = promedios[j] < promedios[j + 1]
            elif orden == "ASC":
                condicion = promedios[j] > promedios[j + 1]

            if condicion:
                # Intercambio paralelo en todas las estructuras
                promedios[j], promedios[j + 1] = promedios[j + 1], promedios[j]
                nombres[j], nombres[j + 1] = nombres[j + 1], nombres[j]
                generos[j], generos[j + 1] = generos[j + 1], generos[j]
                legajos[j], legajos[j + 1] = legajos[j + 1], legajos[j]
                matriz[j], matriz[j + 1] = matriz[j + 1], matriz[j]


# ==============================================================================
# PUNTO 5: MATERIA/S CON MAYOR PROMEDIO GENERAL
# ==============================================================================

def mostrar_una_materia(indice_materia: int, promedio_materia: float) -> None:
    """
    Muestra el nombre formateado (MATERIA_indice +1) y el promedio de una materia.
    """
    print(f"-> MATERIA_{indice_materia + 1} | Promedio General: {promedio_materia:.2f}")


def mostrar_materias_mayor_promedio(matriz: list) -> None:
    """
    Calcula el promedio general de cada columna (materia), identifica el máximo
    y muestra todas las materias que alcanzan ese promedio mayor.
    """
    cant_estudiantes = len(matriz)
    cant_materias = len(matriz[0])
    promedios_materias = []

    # Calcular promedio por columna
    for j in range(cant_materias):
        suma_columna = 0
        for i in range(cant_estudiantes):
            suma_columna += matriz[i][j]
        promedios_materias.append(suma_columna / cant_estudiantes)

    # Buscar el mayor promedio
    mayor_promedio = promedios_materias[0]
    for prom in promedios_materias:
        if prom > mayor_promedio:
            mayor_promedio = prom

    # Mostrar todas las materias que empatan en el mayor promedio
    print("\n--- MATERIA/S CON MAYOR PROMEDIO GENERAL ---")
    for j in range(cant_materias):
        if promedios_materias[j] == mayor_promedio:
            mostrar_una_materia(j, promedios_materias[j])


# ==============================================================================
# PUNTO 6: BUSCAR ESTUDIANTE POR LEGAJO
# ==============================================================================

def buscar_indice_por_legajo(legajo_buscado: int, legajos: list) -> int:
    """
    Busca un legajo en la lista de legajos y retorna su índice.
    Retorna -1 si no lo encuentra.
    """
    for i in range(len(legajos)):
        if legajos[i] == legajo_buscado:
            return i
    return -1


# ==============================================================================
# PUNTO 7: FRECUENCIA DE CALIFICACIONES POR MATERIA
# ==============================================================================

def contar_frecuencia_notas_materia(matriz: list, numero_materia: int) -> list:
    """
    Recibe la matriz de calificaciones y el número de materia (1 a 5).
    Retorna una lista de 10 elementos donde el índice 0 corresponde a la nota 1,
    el índice 1 a la nota 2, ..., y el índice 9 a la nota 10.
    """
    frecuencias = [0] * 10
    indice_columna = numero_materia - 1

    for i in range(len(matriz)):
        nota = matriz[i][indice_columna]
        frecuencias[nota - 1] += 1

    return frecuencias


def mostrar_frecuencias_materia(numero_materia: int, frecuencias: list) -> None:
    """
    Muestra por consola cuántas veces se repite cada calificación del 1 al 10 en la materia.
    """
    print(f"\n--- FRECUENCIA DE CALIFICACIONES EN MATERIA_{numero_materia} ---")
    for i in range(len(frecuencias)):
        print(f"Nota {i + 1:2d}: {frecuencias[i]} vez/veces")