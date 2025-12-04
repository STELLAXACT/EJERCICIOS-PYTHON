import os  # Importamos el módulo 'os' para realizar operaciones del sistema como limpiar la pantalla
from random import uniform  # Importamos 'uniform' para generar números aleatorios con decimales en un rango definido

# Función para llenar la lista de estudiantes y asignarles notas

def llenarLista():
    cantidadEstudiantes = int(input("Ingresa la cantidad de estudiantes: "))  # Solicitamos la cantidad de estudiantes y convertimos a entero
    estudiantes = {}  # Inicializamos un diccionario para almacenar los nombres de los estudiantes y sus notas

    for i in range(cantidadEstudiantes):  # Iteramos según la cantidad de estudiantes ingresada
        nombre = input("Nombres de los Estudiantes: ")  # Solicitamos el nombre del estudiante
        notas = [round(uniform(0, 5), 2) for _ in range(3)]  # Generamos 3 notas aleatorias entre 0 y 5 con dos decimales
        estudiantes[nombre] = notas  # Asignamos las notas al estudiante en el diccionario

    return estudiantes  # Retornamos el diccionario de estudiantes con sus notas

# Función para mostrar la lista de estudiantes con sus respectivas notas

def mostrarLista(estudiantes):
    print("\nA continuación se le mostrará los estudiantes anotados con sus respectivas notas: \n")
    for nombre, notas in estudiantes.items():  # Recorremos el diccionario de estudiantes
        print(f"Estudiante: {nombre}")  # Mostramos el nombre del estudiante
        print(f"Notas: {notas}\n")  # Mostramos las notas asignadas

# Función para calcular los promedios de las notas de cada estudiante

def calcularPromedios(estudiantes):
    promedios = []  # Inicializamos una lista vacía para almacenar los promedios
    for nombre, notas in estudiantes.items():  # Recorremos el diccionario de estudiantes
        promedio = round(sum(notas) / len(notas), 2)  # Calculamos el promedio redondeado a dos decimales
        promedios.append((nombre, promedio))  # Añadimos una tupla con el nombre y su promedio a la lista
    return sorted(promedios, key=lambda x: x[1], reverse=True)  # Retornamos la lista ordenada por promedio descendente

# Función para mostrar los puestos de los estudiantes según sus promedios

def mostrarPuestos(promedios):
    print("\nPuestos de los estudiantes de mayor a menor promedio:\n")
    for i, (nombre, promedio) in enumerate(promedios, start=1):  # Enumeramos la lista ordenada de promedios
        print(f"{i}. {nombre} - Promedio: {promedio}")  # Mostramos el puesto, nombre y promedio del estudiante

# Función para mostrar al estudiante con el mejor promedio

def mostrarMejorPromedio(promedios):
    mejorEstudiante = promedios[0]  # El primer elemento de la lista ordenada tiene el mejor promedio
    print(f"\nEl estudiante con el mejor promedio es {mejorEstudiante[0]} con un promedio de {mejorEstudiante[1]}\n")  # Mostramos el mejor promedio

# Función principal del menú

def menu_principal():
    menu = True  # Variable de control para el ciclo del menú
    estudiantes = {}  # Inicializamos el diccionario de estudiantes vacío

    while menu:  # Ciclo principal del menú
        print("\nBienvenido Profesor, a continuación selecciona el punto dado a saber")
        opcion = input("\n0. Salir del sistema \n1. Llenar lista de estudiantes \n2. Lista de los estudiantes \n3. Puestos en el salón (Mayor a menor)   \nSeleccione la opción: ")  # Mostramos el menú y solicitamos una opción

        if opcion == "0":  # Opción para salir del sistema
            print("Saliendo del sistema...")  # Mensaje de salida
            menu = False  # Cambiamos la variable de control para terminar el ciclo

        elif opcion == "1":  # Opción para llenar la lista de estudiantes
            print("\nHas seleccionado la opción 1: Nombres de los Estudiantes del Curso.")
            input("\nPresiona Enter para continuar y limpiar la pantalla...")  # Pausa antes de limpiar la pantalla
            os.system('cls' if os.name == 'nt' else 'clear')  # Limpia la pantalla según el sistema operativo
            print("Pantalla limpia. Continúa con la funcionalidad de la opción 1.\n")
            estudiantes = llenarLista()  # Llamamos a la función para llenar la lista de estudiantes

        elif opcion == "2":  # Opción para mostrar la lista de estudiantes con sus notas
            print("\nHas seleccionado la opción 2: Notas de los Estudiantes Seleccionados.")
            input("\nPresiona Enter para continuar y limpiar la pantalla...")  # Pausa antes de limpiar la pantalla
            os.system('cls' if os.name == 'nt' else 'clear')  # Limpia la pantalla según el sistema operativo
            print("Pantalla limpia. Continúa con la funcionalidad de la opción 2.\n")

            if estudiantes:  # Verificamos si hay estudiantes en la lista
                mostrarLista(estudiantes)  # Mostramos la lista de estudiantes con sus notas
            else:
                print("\nNo hay estudiantes en la lista. Por favor, utilice la opción 1 para agregar estudiantes primero.\n")  # Mensaje si la lista está vacía

        elif opcion == "3":  # Opción para mostrar los puestos de los estudiantes según sus promedios
            print("\nHas seleccionado la opción 3: Promedio de Cada Estudiante.")
            input("\nPresiona Enter para continuar y limpiar la pantalla...")  # Pausa antes de limpiar la pantalla
            os.system('cls' if os.name == 'nt' else 'clear')  # Limpia la pantalla según el sistema operativo
            print("Pantalla limpia. Continúa con la funcionalidad de la opción 3.\n")

            if estudiantes:  # Verificamos si hay estudiantes en la lista
                promedios = calcularPromedios(estudiantes)  # Calculamos los promedios de los estudiantes
                mostrarPuestos(promedios)  # Mostramos los puestos de los estudiantes
                mostrarMejorPromedio(promedios)  # Mostramos el mejor promedio
            else:
                print("\nNo hay estudiantes en la lista. Por favor, utilice la opción 1 para agregar estudiantes primero.\n")  # Mensaje si la lista está vacía

        else:  # Opción inválida
            print("\nOpción inválida. Por favor, selecciona una opción válida.")  # Mensaje de error para opción no válida

# Solicitar al usuario si desea ingresar al sistema
ingreso = input("¿Deseas ingresar al sistema? (si/no): ")

if ingreso.strip().lower() == "si":  # Verificamos si la respuesta es 'si'
    menu_principal()  # Llamamos a la función del menú principal
elif ingreso.strip().lower() == "no":  # Verificamos si la respuesta es 'no'
    print("Hasta luego.")  # Mensaje de despedida
else:  # Cualquier otra respuesta
    print("Hubo caracteres no permitidos (por favor, vuelva a correr el programa).")  # Mensaje de error para entrada inválida
