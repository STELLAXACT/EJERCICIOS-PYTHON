# TALLER 6 PYTHON
# AUTOR(A): JOSE MANUEL MORENO OSORIO
# FECHA: 24/11/2025

from datetime import date
hoy = date.today()      # fecha actual
print("Hoy es el día:", hoy)
print()

print("=== TALLER 6: CICLOS ITERATIVOS CON LA SENTENCIA WHILE ===")
print()

# ---------------------------------------------------------------
# 1. CICLO CONTROLADO POR CONTADOR
# ---------------------------------------------------------------

num1 = int(input("Digite un número: "))
print("\n*** Ciclo controlado por contador ***")

i = 1
while i <= num1:
    print(i)
    i += 1

print("(Fin del ciclo)")
print()

# ---------------------------------------------------------------
# 2. CICLO CONTROLADO POR EVENTO
# ---------------------------------------------------------------

print("*** Ciclo controlado por evento ***")
i = 1
numero_real = 5
numero2 = int(input("Digite un número de 1 a 10: "))

while numero2 != numero_real:
    i += 1
    numero2 = int(input("Digite un número de 1 a 10: "))

print("¡Acertaste en el intento No.", i, "!")
print("(Fin del ciclo)")
print()

# ---------------------------------------------------------------
# 3. CICLO ABORTADO CON BREAK
# ---------------------------------------------------------------

print("*** Ciclo abortado con la sentencia break ***")

amistad = input("Digite el nombre de una amistad: ")
amistad = amistad.upper()

for character in amistad:
    print(character)
    if character == "A":
        print("Se encontró la letra 'A', el ciclo se detiene.")
        break

print("(Fin del ciclo)")
print()

print("FIN")
