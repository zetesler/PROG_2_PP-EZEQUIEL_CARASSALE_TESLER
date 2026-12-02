
# ꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖ TP 4 ꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖ


# ==============================================================================
# FUNCIONES DE VALIDACIÓN 
# ==============================================================================

def validar_entero_rango(mensaje: str, minimo: int, maximo: int) -> int:
    """
    Solicita un número entero al usuario y valida que se encuentre dentro de [minimo, maximo].
    """
    entrada = input(mensaje).strip()
    while not entrada.isdigit() or not (minimo <= int(entrada) <= maximo):
        print(f"Error: Debe ingresar un número entero entre {minimo} y {maximo}.")
        entrada = input(mensaje).strip()
    return int(entrada)


def validar_legajo(mensaje: str, lista_estudiantes: list) -> int:
    """
    Valida que el legajo sea un entero de 5 cifras (10000 a 99999) y que no esté repetido.
    """
    legajo_valido = False
    legajo = 0

    while not legajo_valido:
        entrada = input(mensaje).strip()
        if entrada.isdigit() and 10000 <= int(entrada) <= 99999:
            legajo = int(entrada)
            existe = False
            for est in lista_estudiantes:
                if est["legajo"] == legajo:
                    existe = True
                    break
            if not existe:
                legajo_valido = True
            else:
                print("Error: Ese legajo ya existe en la lista.")
        else:
            print("Error: El legajo debe ser un número entero de 5 cifras (10000 - 99999).")

    return legajo


def validar_nombre(mensaje: str) -> str:
    """
    Valida que el nombre no esté vacío y contenga únicamente letras y espacios.
    """
    nombre = input(mensaje).strip()
    while len(nombre) == 0 or not nombre.replace(" ", "").isalpha():
        print("Error: El nombre no puede estar vacío y solo debe contener letras.")
        nombre = input(mensaje).strip()
    return nombre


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
    Valida que la nota sea un número entero entre 1 y 10.
    """
    return validar_entero_rango(mensaje, 1, 10)


def validar_nombre_archivo(mensaje: str, extension: str) -> str:
    """
    Valida que el nombre de archivo ingresado no sea vacío y asegura que termine
    con la extensión esperada ('.csv' o '.json').
    """
    nombre_archivo = input(mensaje).strip()
    while len(nombre_archivo) == 0:
        print("Error: El nombre del archivo no puede estar vacío.")
        nombre_archivo = input(mensaje).strip()

    if not nombre_archivo.lower().endswith(extension.lower()):
        nombre_archivo += extension

    return nombre_archivo


# ==============================================================================
# PUNTO 1: CARGA DE DATOS DESDE ARCHIVO CSV
# ==============================================================================

def cargar_desde_csv(lista_estudiantes: list) -> bool:
    """
    Solicita el nombre de un archivo CSV por consola, lo lee usando 'with open'
    y carga los registros en 'lista_estudiantes'.
    Formato esperado por línea: legajo,nombre,genero,n1,n2,n3,n4,n5,promedio
    Retorna True si la carga fue exitosa, False en caso contrario.
    """
    ruta_archivo = validar_nombre_archivo("Ingrese el nombre del archivo CSV (ej. estudiantes.csv): ", ".csv")

    nueva_lista = []
    numero_linea = 0

    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            numero_linea += 1
            linea_limpia = linea.strip()

            if len(linea_limpia) == 0:
                continue

            campos = linea_limpia.split(",")
            # Si la primera línea es un encabezado de texto, la saltamos
            if numero_linea == 1 and not campos[0].strip().isdigit():
                continue

            if len(campos) != 9:
                print(f"[ADVERTENCIA] Línea {numero_linea} ignorada por formato inválido: {linea_limpia}")
                continue

            legajo_str = campos[0].strip()
            nombre = campos[1].strip()
            genero = campos[2].strip().upper()

            if not legajo_str.isdigit() or genero not in ["F", "M", "X"]:
                print(f"[ADVERTENCIA] Línea {numero_linea} con datos inválidos: {linea_limpia}")
                continue

            notas = []
            notas_validas = True
            for i in range(3, 8):
                nota_str = campos[i].strip()
                if nota_str.isdigit() and 1 <= int(nota_str) <= 10:
                    notas.append(int(nota_str))
                else:
                    notas_validas = False
                    break

            if not notas_validas:
                print(f"[ADVERTENCIA] Línea {numero_linea} con notas fuera de rango: {linea_limpia}")
                continue

            prom_str = campos[8].strip()
            if prom_str.replace(".", "", 1).isdigit():
                promedio = float(prom_str)
            else:
                promedio = 0.0

            estudiante = {
                "legajo": int(legajo_str),
                "nombre": nombre,
                "genero": genero,
                "notas": notas,
                "promedio": promedio
            }
            nueva_lista.append(estudiante)

    if len(nueva_lista) == 0:
        print("\n[ADVERTENCIA] No se encontraron registros válidos dentro del archivo CSV.")
        return False

    lista_estudiantes.clear()
    lista_estudiantes.extend(nueva_lista)
    print(f"\nSe cargaron {len(lista_estudiantes)} estudiante(s) desde '{ruta_archivo}'.")
    return True


# ==============================================================================
# PUNTO 2: CARGA DE DATOS EN LISTA DE DICCIONARIOS (MANUAL O HARDCODEADA)
# ==============================================================================

def cargar_estudiantes_manual_o_prueba(lista_estudiantes: list, cantidad: int = 1000) -> None:
    """
    Carga los datos de los estudiantes en la lista de diccionarios.
    Permite elegir entre carga automática de prueba (1000 estudiantes) o carga manual validada.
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
                "legajo": 10000 + i,
                "nombre": nombre_completo,
                "genero": generos_base[i % 3],
                "notas": notas,
                "promedio": 0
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
                "legajo": legajo,
                "nombre": nombre,
                "genero": genero,
                "notas": notas,
                "promedio": 0
            }
            lista_estudiantes.append(estudiante)

        print("\nCarga manual completada exitosamente.")


# ==============================================================================
# PUNTO 3: PARADIGMA FUNCIONAL - NORMALIZAR Y CONVERTIR STR A MAYÚSCULAS
# ==============================================================================

def normalizar_estudiante_mayusculas(estudiante: dict) -> dict:
    """
    Toma un diccionario de estudiante y retorna una nueva versión con todos
    sus campos de tipo str ('nombre' y 'genero') normalizados (sin espacios extra)
    y convertidos a mayúsculas.
    """
    return {
        "legajo": estudiante["legajo"],
        "nombre": " ".join(estudiante["nombre"].strip().split()).upper(),
        "genero": estudiante["genero"].strip().upper(),
        "notas": estudiante["notas"],
        "promedio": estudiante["promedio"]
    }


def normalizar_lista_estudiantes(lista_estudiantes: list) -> list:
    """
    Utiliza la función de orden superior 'map' para aplicar la normalización
    a mayúsculas sobre toda la lista de estudiantes.
    """
    return list(map(normalizar_estudiante_mayusculas, lista_estudiantes))


# ==============================================================================
# PUNTO 4: MOSTRAR UNO Y MOSTRAR TODOS
# ==============================================================================

def mostrar_encabezado_tabla() -> None:
    """
    Imprime el encabezado requerido: LEGAJO | NOMBRE | GENERO | N1 | N2 | N3 | N4 | N5 | PROM
    """
    print("\n" + "=" * 80)
    print(f"{'LEGAJO':<8} | {'NOMBRE':<20} | {'GENERO':^6} | {'N1':>2} | {'N2':>2} | {'N3':>2} | {'N4':>2} | {'N5':>2} | {'PROM':>5}")
    print("=" * 80)


def mostrar_un_estudiante(estudiante: dict) -> None:
    """
    Muestra los datos de un único estudiante alineados bajo el encabezado.
    """
    notas = estudiante["notas"]
    prom = estudiante["promedio"]
    prom_str = f"{prom:.2f}" if prom > 0 else "0"

    print(
        f"{estudiante['legajo']:<8} | "
        f"{estudiante['nombre']:<20} | "
        f"{estudiante['genero']:^6} | "
        f"{notas[0]:>2} | {notas[1]:>2} | {notas[2]:>2} | {notas[3]:>2} | {notas[4]:>2} | "
        f"{prom_str:>5}"
    )


def mostrar_todos_estudiantes(lista_estudiantes: list) -> None:
    """
    Recorre todos los elementos de la lista con un ciclo for y llama a 'mostrar_un_estudiante'.
    """
    mostrar_encabezado_tabla()
    for estudiante in lista_estudiantes:
        mostrar_un_estudiante(estudiante)
    print("=" * 80)


# ==============================================================================
# PUNTO 5: PARADIGMA FUNCIONAL - CALCULAR PROMEDIO CON LAMBDA Y MAP
# ==============================================================================

# Función lambda que recibe una lista de notas y calcula su promedio redondeado a 2 decimales
calcular_promedio_lambda = lambda notas: round(sum(notas) / len(notas), 2)


def mapear_promedios_estudiantes(lista_estudiantes: list) -> list:
    """
    Utiliza 'map' y 'lambda' para calcular el promedio de cada estudiante mediante
    'calcular_promedio_lambda' y actualizar la clave 'promedio' en cada diccionario.
    """
    return list(
        map(
            lambda est: {
                "legajo": est["legajo"],
                "nombre": est["nombre"],
                "genero": est["genero"],
                "notas": est["notas"],
                "promedio": calcular_promedio_lambda(est["notas"])
            },
            lista_estudiantes
        )
    )


# ==============================================================================
# PUNTO 6: ORDENAR ESTUDIANTES POR PROMEDIO (ASC o DESC)
# ==============================================================================

def ordenar_estudiantes_por_promedio(lista_estudiantes: list, orden: str = "DESC") -> None:
    """
    Ordena la lista de diccionarios según la clave 'promedio' utilizando el método
    de burbujeo (Bubble Sort).
    Parámetro 'orden': "ASC" o "DESC".
    """
    n = len(lista_estudiantes)
    orden = orden.upper()

    for i in range(n - 1):
        intercambio = False
        for j in range(n - 1 - i):
            condicion = False
            if orden == "DESC":
                condicion = lista_estudiantes[j]["promedio"] < lista_estudiantes[j + 1]["promedio"]
            elif orden == "ASC":
                condicion = lista_estudiantes[j]["promedio"] > lista_estudiantes[j + 1]["promedio"]

            if condicion:
                lista_estudiantes[j], lista_estudiantes[j + 1] = lista_estudiantes[j + 1], lista_estudiantes[j]
                intercambio = True

        if not intercambio:
            break


# ==============================================================================
# PUNTO 7: PARADIGMA FUNCIONAL - FILTER DE ESTUDIANTES CON PROMEDIO < 4
# ==============================================================================

def filtrar_desaprobados(lista_estudiantes: list) -> list:
    """
    Utiliza 'filter' y 'lambda' bajo el paradigma funcional para retornar
    únicamente los estudiantes cuyo promedio sea estrictamente menor a 4.
    """
    return list(filter(lambda est: est["promedio"] < 4, lista_estudiantes))


# ==============================================================================
# PUNTO 8: MATERIA/S CON MAYOR PROMEDIO GENERAL
# ==============================================================================

def mostrar_una_materia(indice_materia: int, promedio_materia: float) -> None:
    """
    Muestra el nombre de la materia (MAT_indice+1) y su promedio general.
    """
    print(f"-> MAT_{indice_materia + 1} | Promedio General: {promedio_materia:.2f}")


def mostrar_materias_mayor_promedio(lista_estudiantes: list) -> None:
    """
    Recorre todos los estudiantes para calcular el promedio de cada una de las 5 materias
    y muestra aquella/s con mayor promedio general.
    """
    cantidad_estudiantes = len(lista_estudiantes)
    cantidad_materias = 5
    promedios_materias = []

    for j in range(cantidad_materias):
        suma_materia = 0
        for estudiante in lista_estudiantes:
            suma_materia += estudiante["notas"][j]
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
# PUNTO 9: BUSCAR ESTUDIANTE POR LEGAJO
# ==============================================================================

def buscar_estudiante_por_legajo(lista_estudiantes: list, legajo_buscado: int):
    """
    Recorre la lista de diccionarios buscando un estudiante por su legajo.
    Retorna el diccionario si lo encuentra, o None si no existe.
    """
    for estudiante in lista_estudiantes:
        if estudiante["legajo"] == legajo_buscado:
            return estudiante
    return None


# ==============================================================================
# PUNTO 10: FRECUENCIA DE CALIFICACIONES POR MATERIA
# ==============================================================================

def contar_frecuencia_notas_materia(lista_estudiantes: list, numero_materia: int) -> list:
    """
    Recibe la lista de diccionarios y el número de materia (1 a 5).
    Retorna una lista de 10 elementos donde el índice 0 corresponde a la nota 1
    y el índice 9 a la nota 10.
    """
    frecuencias = [0] * 10
    indice_materia = numero_materia - 1

    for estudiante in lista_estudiantes:
        nota = estudiante["notas"][indice_materia]
        frecuencias[nota - 1] += 1

    return frecuencias


def mostrar_frecuencia_notas(numero_materia: int, frecuencias: list) -> None:
    """
    Muestra cuántas veces se repite cada nota (1 a 10) en la materia seleccionada.
    """
    print(f"\n--- FRECUENCIA DE CALIFICACIONES EN MAT_{numero_materia} ---")
    for i in range(len(frecuencias)):
        print(f"Nota {i + 1:2d}: {frecuencias[i]} vez/veces")


# ==============================================================================
# PUNTO 11: GUARDAR LISTA DE DICCIONARIOS EN ARCHIVO JSON
# ==============================================================================

def guardar_en_json(lista_estudiantes: list) -> None:
    """
    Guarda la lista de diccionarios en un archivo JSON utilizando 'with open'
    y respetando el formato exacto solicitado en el ejemplo del enunciado.
    """
    ruta_archivo = validar_nombre_archivo("Ingrese el nombre del archivo JSON a guardar (ej. salida.json): ", ".json")

    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        archivo.write("[\n")
        total = len(lista_estudiantes)

        for i in range(total):
            est = lista_estudiantes[i]
            notas_str = f"[{est['notas'][0]}, {est['notas'][1]}, {est['notas'][2]}, {est['notas'][3]}, {est['notas'][4]}]"
            nombre_escapado = est["nombre"].replace('"', '\\"')

            archivo.write("  {\n")
            archivo.write(f'    "legajo": {est["legajo"]},\n')
            archivo.write(f'    "nombre": "{nombre_escapado}",\n')
            archivo.write(f'    "genero": "{est["genero"]}",\n')
            archivo.write(f'    "notas": {notas_str},\n')
            archivo.write(f'    "promedio": {est["promedio"]}\n')

            if i < total - 1:
                archivo.write("  },\n")
            else:
                archivo.write("  }\n")

        archivo.write("]\n")

    print(f"\nDatos guardados correctamente en '{ruta_archivo}'.")