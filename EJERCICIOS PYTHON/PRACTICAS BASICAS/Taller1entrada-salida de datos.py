# TALLER 1: ENTRADA - SALIDA DE DATOS
# AUTOR(A): JOSE MANUEL MORENO OSORIO
# FECHA: 22/11/2025

from datetime import date

hoy = date.today()  # fecha actual
print("Hoy es el día:", hoy)

# Entrada de datos
n1 = int(input("Digite el primer número: "))
n2 = int(input("Digite el segundo número: "))

# Operaciones
suma = n1 + n2
resta = n1 - n2
producto = n1 * n2
division = n1 / n2 if n2 != 0 else "No se puede dividir entre cero"

# Resultados
print("\nRESULTADOS:")
print("La suma es =", suma)
print("La resta es =", resta)
print("La multiplicación es =", producto)
print("La división es =", division)

print("\nFIN DEL PROGRAMA")
