# TALLER 3 PYTHON
# AUTOR(A): JOSE MANUEL MORENO OSORIO
# FECHA: 22/11/2025

from datetime import date

def mostrar_fecha():
    hoy = date.today()
    print("Hoy es el día:", hoy)
    print()

def comparar_numeros():
    while True:
        try:
            a = int(input("Digite el valor de A: "))
            b = int(input("Digite el valor de B: "))
            break
        except ValueError:
            print("⚠️ Por favor ingrese solo números enteros.\n")

    if a >= b:
        print("A es mayor o igual a B")
    else:
        print("A es menor que B")
    print()

def verificar_cursos():
    print("=== Verificación de cursos ===")
    curso1 = "Requerimientos"
    curso2 = "Algoritmos"

    print("El curso1 es:", curso1)
    print("El curso2 es:", curso2)

    if curso1 == "Requerimientos" and curso2 == "Algoritmos":
        print("Usted estudia Programación de Software")
    else:
        print("Usted estudia otro programa diferente a Programación de Software")
    print()

def analizar_frase():
    frase = input("Digite una oración: ")

    print("La frase en MAYÚSCULAS es:", frase.upper())

    longitud = len(frase)
    print("La longitud de la frase es:", longitud, "caracteres")

    if longitud > 10:
        print("La frase contiene más de 10 caracteres")
    else:
        print("La frase contiene 10 o menos caracteres")
    print()

def main():
    print("\n*** INICIO DEL PROGRAMA ***\n")
    mostrar_fecha()
    comparar_numeros()
    verificar_cursos()
    analizar_frase()
    print("*** FIN DEL PROGRAMA ***")

main()
