# TALLER 2 PYTHON
# AUTOR(A): JOSE MANUEL MORENO OSORIO
# FECHA: 22/11/2025

from datetime import date

# Fecha actual
hoy = date.today()
print("Hoy es el día:", hoy)

# -------------------------------
# PARTE 1: Manejo de números
# -------------------------------
a = int(input("Digite el primer número: "))
b = int(input("Digite el segundo número: "))
c = int(input("Digite el tercer número: "))

lista = [a, b, c]

print("\n=== Resultados Numéricos ===")
print("El valor máximo es:", max(lista))
print("El valor mínimo es:", min(lista))
print("La suma de los 3 números es:", sum(lista))

# Redondeo de decimales
z = float(input("\nDigite un número con decimales: "))
redondeado = round(z)
print("El valor de", z, "redondeado es:", redondeado)

# -------------------------------
# PARTE 2: Manejo de cadenas
# -------------------------------
frase = input("\nDigite una oración: ")

print("\n=== Transformaciones de Texto ===")
print("La frase en mayúsculas es:", frase.upper())
print("La frase en minúsculas es:", frase.lower())
print("La frase con mayúscula inicial es:", frase.capitalize())
print("La frase con palabras en mayúsculas es:", frase.title())
print("La longitud de la frase es:", len(frase), "caracteres")

print("\nFIN")
