
# ꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖ TP 2 ꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖ


# ==============================================================================
# FUNCIONES DE VALIDACIÓN
# ==============================================================================

def validar_entero_rango(mensaje: str, minimo: int, maximo: int) -> int:
    """
    Solicita un número entero al usuario y valida que se encuentre dentro del rango [minimo, maximo].
    """
    entrada = input(mensaje).strip()
    while not entrada.isdigit() or not (minimo <= int(entrada) <= maximo):
        print(f"Error: Debe ingresar un número entero entre {minimo} y {maximo}.")
        entrada = input(mensaje).strip()
    return int(entrada)


def validar_legajo(mensaje: str, lista_estudiantes: list) -> int:
    """
    Valida que el legajo sea un entero de 5 cifras (10000 a 99999) y que no exista previamente
    en la lista de diccionarios.
    """
    while True:
        entrada = input(mensaje).strip()
        if entrada.isdigit() and 10000 <= int(entrada) <= 99999:
            legajo = int(entrada)
            existe = False
            for est in lista_estudiantes:
                if est["Legajo"] == legajo:
                    existe = True
                    break
            if not existe:
                return legajo
            else:
                print("Error: Ese legajo ya se encuentra registrado.")
        else:
            print("Error: El legajo debe ser un número entero de 5 cifras (10000 - 99999).")


def validar_nombre(mensaje: str) -> str:
    """
    Valida que el nombre no esté vacío y contenga únicamente letras y espacios.
    """
    nombre = input(mensaje).strip()
    while len(nombre) == 0 or not nombre.replace(" ", "").isalpha():
        print("Error: El nombre no puede estar vacío y solo debe contener letras.")
        nombre = input(mensaje).strip()
    return nombre.title()


def validar_genero(mensaje: str) -> str:
    """
    Valida que el género ingresado sea 'F', 'M' o 'X'.
    """
    generos_validos = ["F", "M", "X"]
    genero = input(mensaje).strip().upper()
    while genero not in generos_validos:
        print("Error: El género debe ser 'F', 'M' o 'X'.")
        genero = input(mensaje).strip().upper()
    return genero


def validar_nota(mensaje: str) -> int:
    """
    Valida que la calificación sea un número entero entre 1 y 10.
    """
    return validar_entero_rango(mensaje, 1, 10)


# ==============================================================================
# PUNTO 1: CARGA DE DATOS EN LA LISTA DE DICCIONARIOS
# ==============================================================================

def cargar_estudiantes(lista_estudiantes: list, cantidad: int = 1000) -> None:
    """
    Carga los datos de los estudiantes en una lista de diccionarios.
    Permite elegir entre carga automática de prueba (1000 estudiantes hardcodeados/generados)
    o carga manual por teclado.
    """
    lista_estudiantes.clear()

    print("\n--- MODO DE CARGA DE DATOS ---")
    print(f"1 - Carga automática de prueba ({cantidad} estudiantes predefinidos)")
    print("2 - Carga manual por teclado")
    modo = validar_entero_rango("Seleccione una opción (1 o 2): ", 1, 2)

    if modo == 1:
        nombres_base = [
            "Ana", "Luis", "Carla", "Juan", "Maria", "Pedro", "Lucia", "Diego",
            "Sofia", "Mateo", "Elena", "Lucas", "Paula", "Tomas", "Clara", "Bruno",
            "Valentina", "Nicolas", "Camila", "Julian"
        ]
        apellidos_base = [
            "Gomez", "Perez", "Diaz", "Sosa", "Ruiz", "Silva", "Paz", "Vera",
            "Luna", "Rios", "Cruz", "Mora", "Ortiz", "Vega", "Soto", "Gil",
            "Rey", "Roa", "Fer", "Mar"
        ]
        generos_base = ["F", "M", "X"]

        for i in range(cantidad):
            nombre_completo = f"{nombres_base[i % len(nombres_base)]} {apellidos_base[(i // len(nombres_base)) % len(apellidos_base)]}"
            notas = [((i * 3 + j * 7) % 10) + 1 for j in range(5)]

            estudiante = {
                "Legajo": 10000 + i,
                "Nombre": nombre_completo,
                "Género": generos_base[i % 3],
                "Notas": notas,
                "Promedio": 0.0
            }
            lista_estudiantes.append(estudiante)

        print(f"\nSe cargaron exitosamente los {cantidad} estudiantes de prueba.")

    else:
        for i in range(cantidad):
            print(f"\n--- Estudiante {i + 1} de {cantidad} ---")
            legajo = validar_legajo("Ingrese Legajo (5 cifras): ", lista_estudiantes)
            nombre = validar_nombre("Ingrese Nombre: ")
            genero = validar_genero("Ingrese Género (F / M / X): ")

            notas = []
            for j in range(5):
                nota = validar_nota(f"Ingrese calificación para MAT_{j + 1} (1-10): ")
                notas.append(nota)

            estudiante = {
                "Legajo": legajo,
                "Nombre": nombre,
                "Género": genero,
                "Notas": notas,
                "Promedio": 0.0
            }
            lista_estudiantes.append(estudiante)

        print("\nCarga manual finalizada correctamente.")


# ==============================================================================
# PUNTO 2: MOSTRAR UNO Y MOSTRAR TODOS
# ==============================================================================

def mostrar_un_estudiante(estudiante: dict) -> None:
    """
    Muestra los datos de un único estudiante respetando el orden de columnas del encabezado:
    LEGAJO | NOMBRE | GENERO | N1 | N2 | N3 | N4 | N5 | PROM
    """
    notas = estudiante["Notas"]
    prom_str = f"{estudiante['Promedio']:.2f}" if estudiante["Promedio"] > 0 else "S/C"
    print(
        f"{estudiante['Legajo']:<8} | "
        f"{estudiante['Nombre']:<18} | "
        f"{estudiante['Género']:^6} | "
        f"{notas[0]:>2} | {notas[1]:>2} | {notas[2]:>2} | {notas[3]:>2} | {notas[4]:>2} | "
        f"{prom_str:>5}"
    )


def mostrar_encabezado_tabla() -> None:
    """
    Imprime el encabezado requerido para el listado de estudiantes.
    """
    print("\n" + "=" * 78)
    print(f"{'LEGAJO':<8} | {'NOMBRE':<18} | {'GENERO':^6} | {'N1':>2} | {'N2':>2} | {'N3':>2} | {'N4':>2} | {'N5':>2} | {'PROM':>5}")
    print("=" * 78)


def mostrar_todos_estudiantes(lista_estudiantes: list) -> None:
    """
    Recorre toda la lista de diccionarios mediante un ciclo for y llama a 'mostrar_un_estudiante'
    para cada elemento.
    """
    mostrar_encabezado_tabla()
    for estudiante in lista_estudiantes:
        mostrar_un_estudiante(estudiante)
    print("=" * 78)


# ==============================================================================
# PUNTO 3: CALCULAR PROMEDIO DE CADA ESTUDIANTE
# ==============================================================================

def calcular_promedio_notas(lista_notas: list) -> float:
    """
    Calcula y retorna el promedio de una lista de 5 calificaciones.
    """
    suma = 0
    for nota in lista_notas:
        suma += nota
    return suma / len(lista_notas)


def actualizar_promedios_estudiantes(lista_estudiantes: list) -> None:
    """
    Recorre la lista de diccionarios, calcula el promedio de cada estudiante
    y lo guarda en su clave 'Promedio'.
    """
    for estudiante in lista_estudiantes:
        estudiante["Promedio"] = calcular_promedio_notas(estudiante["Notas"])


# ==============================================================================
# PUNTO 4: ORDENAR ESTUDIANTES POR PROMEDIO (ASC o DESC)
# ==============================================================================

def ordenar_estudiantes_por_promedio(lista_estudiantes: list, orden: str = "DESC") -> None:
    """
    Ordena in-place la lista de diccionarios según la clave 'Promedio' utilizando el método
    de burbujeo (Bubble Sort).
    Parámetro 'orden': "ASC" (ascendente) o "DESC" (descendente).
    """
    n = len(lista_estudiantes)
    orden = orden.upper()

    for i in range(n - 1):
        intercambio = False
        for j in range(n - 1 - i):
            condicion = False
            if orden == "DESC":
                condicion = lista_estudiantes[j]["Promedio"] < lista_estudiantes[j + 1]["Promedio"]
            elif orden == "ASC":
                condicion = lista_estudiantes[j]["Promedio"] > lista_estudiantes[j + 1]["Promedio"]

            if condicion:
                lista_estudiantes[j], lista_estudiantes[j + 1] = lista_estudiantes[j + 1], lista_estudiantes[j]
                intercambio = True

        # Optimización: si no hubo intercambios en la pasada, ya está ordenado
        if not intercambio:
            break


# ==============================================================================
# PUNTO 5: MATERIA/S CON MAYOR PROMEDIO GENERAL
# ==============================================================================

def mostrar_una_materia(indice_materia: int, promedio_materia: float) -> None:
    """
    Muestra el nombre de la materia con formato MAT_(indice+1) y su promedio general.
    """
    print(f"-> MAT_{indice_materia + 1} | Promedio General: {promedio_materia:.2f}")


def mostrar_materias_mayor_promedio(lista_estudiantes: list) -> None:
    """
    Recorre todos los estudiantes para calcular el promedio general de cada una de las 5 materias,
    encuentra el promedio máximo y muestra todas las materias que lo alcanzan.
    """
    cantidad_estudiantes = len(lista_estudiantes)
    cantidad_materias = 5
    promedios_materias = []

    for j in range(cantidad_materias):
        suma_materia = 0
        for estudiante in lista_estudiantes:
            suma_materia += estudiante["Notas"][j]
        promedios_materias.append(suma_materia / cantidad_estudiantes)

    mayor_promedio = promedios_materias[0]
    for prom in promedios_materias:
        if prom > mayor_promedio:
            mayor_promedio = prom

    print("\n--- MATERIA/S CON MAYOR PROMEDIO GENERAL ---")
    for j in range(cantidad_materias):
        if promedios_materias[j] == mayor_promedio:
            mostrar_una_materia(j, promedios_materias[j])


# ==============================================================================
# PUNTO 6: BUSCAR ESTUDIANTE POR LEGAJO
# ==============================================================================

def buscar_estudiante_por_legajo(lista_estudiantes: list, legajo_buscado: int) -> dict | None:
    """
    Recorre la lista de diccionarios buscando coincidencia exacta con 'legajo_buscado'.
    Retorna el diccionario del estudiante si lo encuentra, o None en caso contrario.
    """
    for estudiante in lista_estudiantes:
        if estudiante["Legajo"] == legajo_buscado:
            return estudiante
    return None


# ==============================================================================
# PUNTO 7: FRECUENCIA DE CALIFICACIONES POR MATERIA
# ==============================================================================

def contar_frecuencia_notas_materia(lista_estudiantes: list, numero_materia: int) -> list:
    """
    Recibe la lista de diccionarios y el número de materia (1 a 5).
    Retorna una lista de 10 elementos donde:
    - índice 0 -> cantidad de veces que se repite la nota 1
    - índice 1 -> cantidad de veces que se repite la nota 2
    ...
    - índice 9 -> cantidad de veces que se repite la nota 10
    """
    frecuencias = [0] * 10
    indice_materia = numero_materia - 1

    for estudiante in lista_estudiantes:
        nota = estudiante["Notas"][indice_materia]
        frecuencias[nota - 1] += 1

    return frecuencias


def mostrar_frecuencia_notas(numero_materia: int, frecuencias: list) -> None:
    """
    Muestra el conteo de repeticiones de cada nota (1 a 10) para la materia indicada.
    """
    print(f"\n--- FRECUENCIA DE CALIFICACIONES EN MAT_{numero_materia} ---")
    for i in range(len(frecuencias)):
        print(f"Nota {i + 1:2d}: {frecuencias[i]} vez/veces")