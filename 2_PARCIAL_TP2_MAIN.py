
# ꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖ TP 2 ꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖ

import TP2_FUNCIONES as fn

def mostrar_menu() -> None:
    """
    Muestra el menú de opciones por consola.
    """
    print("\n" + "=" * 60)
    print("      SISTEMA DE GESTIÓN DE ESTUDIANTES (DICCIONARIOS)")
    print("=" * 60)
    print("1 - Cargar datos de los estudiantes")
    print("2 - Mostrar todos los datos de los estudiantes")
    print("3 - Calcular el promedio de cada estudiante")
    print("4 - Ordenar y mostrar estudiantes por promedio")
    print("5 - Mostrar materia/s con mayor promedio general")
    print("6 - Buscar estudiante por legajo y mostrar sus datos")
    print("7 - Contar repetición de calificaciones en una materia")
    print("8 - Salir del programa")
    print("=" * 60)


def main() -> None:
    """
    Función principal que gestiona el menú anidado en un bucle while usando match.
    """
    lista_estudiantes = []
    datos_cargados = False
    promedios_calculados = False
    ejecutando = True

    while ejecutando:
        mostrar_menu()
        opcion = fn.validar_entero_rango("Ingrese una opción (1-8): ", 1, 8)

        # Nota 1: No se permite acceder a las opciones 2..7 sin antes cargar los datos
        if opcion in [2, 3, 4, 5, 6, 7] and not datos_cargados:
            print("\n[ADVERTENCIA] Primero debe realizar la carga de datos (Opción 1).")
            continue

        match opcion:
            case 1:
                fn.cargar_estudiantes(lista_estudiantes, cantidad=1000)
                datos_cargados = True
                promedios_calculados = False

            case 2:
                fn.mostrar_todos_estudiantes(lista_estudiantes)

            case 3:
                fn.actualizar_promedios_estudiantes(lista_estudiantes)
                promedios_calculados = True
                print("\nPromedios calculados y guardados exitosamente en cada estudiante.")

            case 4:
                if not promedios_calculados:
                    fn.actualizar_promedios_estudiantes(lista_estudiantes)
                    promedios_calculados = True

                print("\nSeleccione el criterio de ordenamiento:")
                print("1 - Descendente (DESC - Mayor a menor promedio)")
                print("2 - Ascendente (ASC - Menor a mayor promedio)")
                criterio = fn.validar_entero_rango("Opción (1 o 2): ", 1, 2)
                param_orden = "DESC" if criterio == 1 else "ASC"

                fn.ordenar_estudiantes_por_promedio(lista_estudiantes, orden=param_orden)
                print(f"\nListado ordenado de forma {param_orden}:")
                fn.mostrar_todos_estudiantes(lista_estudiantes)

            case 5:
                fn.mostrar_materias_mayor_promedio(lista_estudiantes)

            case 6:
                if not promedios_calculados:
                    fn.actualizar_promedios_estudiantes(lista_estudiantes)
                    promedios_calculados = True

                legajo_buscado = fn.validar_entero_rango("Ingrese el legajo a buscar (10000 - 99999): ", 10000, 99999)
                estudiante_encontrado = fn.buscar_estudiante_por_legajo(lista_estudiantes, legajo_buscado)

                if estudiante_encontrado is not None:
                    print("\nEstudiante encontrado:")
                    fn.mostrar_encabezado_tabla()
                    fn.mostrar_un_estudiante(estudiante_encontrado)
                    print("=" * 78)
                else:
                    print(f"\nNo se encontró ningún estudiante con el legajo {legajo_buscado}.")

            case 7:
                num_materia = fn.validar_entero_rango("Ingrese el número de materia (1 a 5): ", 1, 5)
                frecuencias = fn.contar_frecuencia_notas_materia(lista_estudiantes, num_materia)
                fn.mostrar_frecuencia_notas(num_materia, frecuencias)

            case 8:
                print("\nSaliendo del programa. ¡Hasta luego!")
                ejecutando = False


if __name__ == "__main__":
    main()