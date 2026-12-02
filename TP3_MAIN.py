
# ꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖ TP 3 ꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖꔖ


import TP3_FUNCIONES as fn

def mostrar_menu() -> None:
    """
    Imprime el menú principal de opciones por consola.
    """
    print("\n" + "=" * 62)
    print("     SISTEMA DE GESTIÓN DE ESTUDIANTES - ARCHIVOS CSV/JSON")
    print("=" * 62)
    print("1  - Cargar datos desde un archivo CSV")
    print("2  - Cargar datos en la lista de diccionarios (Manual / Prueba)")
    print("3  - Mostrar todos los datos de los estudiantes")
    print("4  - Calcular el promedio de cada estudiante")
    print("5  - Ordenar y mostrar estudiantes por promedio")
    print("6  - Mostrar materia/s con mayor promedio general")
    print("7  - Buscar un estudiante por su legajo")
    print("8  - Ver repetición de calificaciones en una materia")
    print("9  - Guardar los datos en un archivo JSON")
    print("10 - Salir del programa")
    print("=" * 62)


def main() -> None:
    """
    Función principal que gestiona el flujo del menú mediante while y match.
    """
    lista_estudiantes = []
    datos_cargados = False
    promedios_calculados = False
    ejecutando = True

    while ejecutando:
        mostrar_menu()
        opcion = fn.validar_entero_rango("Seleccione una opción (1-10): ", 1, 10)

        # Nota 1: No se puede acceder a los ítems 3 al 9 sin antes haber cargado los datos
        if opcion in [3, 4, 5, 6, 7, 8, 9] and not datos_cargados:
            print("\n[ADVERTENCIA] Primero debe cargar los datos mediante la opción 1 o la opción 2.")
            continue

        match opcion:
            case 1:
                if fn.cargar_desde_csv(lista_estudiantes):
                    datos_cargados = True
                    promedios_calculados = False

            case 2:
                fn.cargar_estudiantes_manual_o_prueba(lista_estudiantes, cantidad=1000)
                datos_cargados = True
                promedios_calculados = False

            case 3:
                fn.mostrar_todos_estudiantes(lista_estudiantes)

            case 4:
                fn.actualizar_promedios_estudiantes(lista_estudiantes)
                promedios_calculados = True
                print("\nPromedios calculados y guardados en cada diccionario correctamente.")

            case 5:
                if not promedios_calculados:
                    fn.actualizar_promedios_estudiantes(lista_estudiantes)
                    promedios_calculados = True

                print("\nSeleccione el orden:")
                print("1 - Descendente (DESC - Mayor a menor promedio)")
                print("2 - Ascendente (ASC - Menor a mayor promedio)")
                criterio = fn.validar_entero_rango("Opción (1 o 2): ", 1, 2)
                orden = "DESC" if criterio == 1 else "ASC"

                fn.ordenar_estudiantes_por_promedio(lista_estudiantes, orden=orden)
                print(f"\nEstudiantes ordenados por promedio ({orden}):")
                fn.mostrar_todos_estudiantes(lista_estudiantes)

            case 6:
                fn.mostrar_materias_mayor_promedio(lista_estudiantes)

            case 7:
                if not promedios_calculados:
                    fn.actualizar_promedios_estudiantes(lista_estudiantes)
                    promedios_calculados = True

                legajo_buscar = fn.validar_entero_rango("Ingrese el legajo a buscar: ", 1, 99999)
                encontrado = fn.buscar_estudiante_por_legajo(lista_estudiantes, legajo_buscar)

                if encontrado is not None:
                    print("\nEstudiante encontrado:")
                    fn.mostrar_encabezado_tabla()
                    fn.mostrar_un_estudiante(encontrado)
                    print("=" * 80)
                else:
                    print(f"\nNo se encontró ningún estudiante con el legajo {legajo_buscar}.")

            case 8:
                num_materia = fn.validar_entero_rango("Ingrese el número de materia (1 a 5): ", 1, 5)
                frecuencias = fn.contar_frecuencia_notas_materia(lista_estudiantes, num_materia)
                fn.mostrar_frecuencia_notas(num_materia, frecuencias)

            case 9:
                fn.guardar_en_json(lista_estudiantes)

            case 10:
                print("\nSaliendo del programa. ¡Hasta luego!")
                ejecutando = False


if __name__ == "__main__":
    main()