

# ꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖ TP 1 ꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖ


import TP1_FUNCIONES as fn

def mostrar_menu() -> None:
    """
    Imprime el menú principal de opciones por consola.
    """
    print("\n" + "=" * 55)
    print("       SISTEMA DE GESTIÓN DE ESTUDIANTES - UTN")
    print("=" * 55)
    print("1 - Cargar datos de estudiantes y calificaciones")
    print("2 - Mostrar todos los datos de los estudiantes")
    print("3 - Calcular promedio de cada estudiante")
    print("4 - Ordenar y mostrar estudiantes por promedio (DESC)")
    print("5 - Mostrar materia/s con mayor promedio general")
    print("6 - Buscar y mostrar estudiante por legajo")
    print("7 - Ver repetición de calificaciones por materia")
    print("8 - Salir del programa")
    print("=" * 55)


def main() -> None:
    """
    Función principal que controla el flujo del programa mediante while y match.
    """
    # Estructuras de datos paralelas
    matriz_calificaciones = []
    lista_nombres = []
    lista_generos = []
    lista_legajos = []
    lista_promedios = []

    datos_cargados = False
    promedios_calculados = False
    ejecutando = True

    while ejecutando:
        mostrar_menu()
        opcion = fn.validar_entero_rango("Seleccione una opción (1-8): ", 1, 8)

        # Validación Nota 1: No se puede acceder a ningún ítem (2 al 7) sin cargar datos
        if opcion in [2, 3, 4, 5, 6, 7] and not datos_cargados:
            print("\n[ADVERTENCIA] Primero debe cargar los datos en la opción 1.")
            continue

        match opcion:
            case 1:
                fn.cargar_datos(
                    matriz_calificaciones,
                    lista_nombres,
                    lista_generos,
                    lista_legajos,
                    cant_estudiantes=30,
                    cant_materias=5
                )
                datos_cargados = True
                promedios_calculados = False
                lista_promedios.clear()

            case 2:
                fn.mostrar_todos_estudiantes(
                    matriz_calificaciones,
                    lista_nombres,
                    lista_generos,
                    lista_legajos,
                    lista_promedios if promedios_calculados else None
                )

            case 3:
                lista_promedios = fn.generar_lista_promedios(matriz_calificaciones)
                promedios_calculados = True
                print("\nPromedios calculados y guardados exitosamente.")
                for i in range(len(lista_nombres)):
                    print(f"Legajo {lista_legajos[i]} ({lista_nombres[i]}): {lista_promedios[i]:.2f}")

            case 4:
                if not promedios_calculados:
                    lista_promedios = fn.generar_lista_promedios(matriz_calificaciones)
                    promedios_calculados = True

                fn.ordenar_estudiantes_por_promedio(
                    matriz_calificaciones,
                    lista_nombres,
                    lista_generos,
                    lista_legajos,
                    lista_promedios,
                    orden="DESC"
                )
                print("\nEstudiantes ordenados por promedio de forma DESCENDENTE:")
                fn.mostrar_todos_estudiantes(
                    matriz_calificaciones,
                    lista_nombres,
                    lista_generos,
                    lista_legajos,
                    lista_promedios
                )

            case 5:
                fn.mostrar_materias_mayor_promedio(matriz_calificaciones)

            case 6:
                if not promedios_calculados:
                    lista_promedios = fn.generar_lista_promedios(matriz_calificaciones)
                    promedios_calculados = True

                legajo_buscar = fn.validar_entero_rango("Ingrese el legajo a buscar (10000 - 99999): ", 10000, 99999)
                indice = fn.buscar_indice_por_legajo(legajo_buscar, lista_legajos)

                if indice != -1:
                    print("\nEstudiante encontrado:")
                    fn.mostrar_un_estudiante(
                        indice,
                        matriz_calificaciones,
                        lista_nombres,
                        lista_generos,
                        lista_legajos,
                        lista_promedios
                    )
                else:
                    print(f"\nNo se encontró ningún estudiante con el legajo {legajo_buscar}.")

            case 7:
                num_materia = fn.validar_entero_rango("Ingrese el número de materia (1 a 5): ", 1, 5)
                frecuencias = fn.contar_frecuencia_notas_materia(matriz_calificaciones, num_materia)
                fn.mostrar_frecuencias_materia(num_materia, frecuencias)

            case 8:
                print("\nSaliendo del programa. ¡Hasta luego!")
                ejecutando = False


if __name__ == "__main__":
    main()