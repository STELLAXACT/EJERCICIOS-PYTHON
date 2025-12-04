# TALLER 4 PYTHON
# AUTOR(A): JOSE MANUEL MORENO OSORIO       
# FECHA: 22/11/2025

from datetime import date

hoy = date.today()          # Fecha actual
print("Hoy es el día:", hoy)
print()

# =====================================================
#   EJERCICIO 1: CLASIFICACIÓN DE TRIÁNGULOS
# =====================================================

print("Ejercicio: Clasificación de Triángulos")
a = int(input("Digite el valor de A: "))
b = int(input("Digite el valor de B: "))
c = int(input("Digite el valor de C: "))
print()

if a == b and b == c:
    print("EL TRIÁNGULO ES EQUILÁTERO")
else:
    if a == b or b == c or a == c:
        print("EL TRIÁNGULO ES ISÓSCELES")
    else:
        print("EL TRIÁNGULO ES ESCALENO")

print()
# =====================================================
#   EJERCICIO 2: CLASIFICACIÓN DE ANIMALES
# =====================================================

animal = input("Digite un animal: ")
animal = animal.upper()      # Convertir a mayúsculas
print()

if animal == "PERRO":
    print("Este animal es el mejor amigo del hombre:", animal)
elif animal == "GATO":
    print("Este animal persigue a los ratones:", animal)
elif animal == "OSO":
    print("Este animal vive en el polo norte:", animal)
else:
    print("No es PERRO, ni es GATO, ni es OSO... es:", animal)

print()
print("FIN")
