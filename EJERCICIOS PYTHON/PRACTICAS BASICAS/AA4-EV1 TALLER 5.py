# TALLER 5 PYTHON
# AUTOR(A): JOSE MANUEL MORENO OSORIO
# FECHA: 24/11/2025

from datetime import date
hoy = date.today()     # fecha actual
print("Hoy es el día:", hoy)
print()

print("TALLER 5: CICLOS ITERATIVOS CON LA SENTENCIA FOR")
print()

# ---------------------------
# 1. CICLO PARA EL PRIMER NÚMERO
# ---------------------------
num1 = int(input("Digite el primer número: "))
num2 = int(input("Digite el segundo número (mayor): "))

print("\nCiclo desde 0 hasta el primer número:")
for i in range(num1):
    print(i)
print("Fin del ciclo\n")

# ---------------------------
# 2. CICLO DESDE num1 HASTA num2
# ---------------------------
print("Ciclo desde el primer número hasta el segundo número:")
for i in range(num1, num2):
    print(i)
print("Fin del ciclo\n")

# ---------------------------
# 3. CICLO CON INCREMENTOS DE 2
# ---------------------------
print("Ciclo desde el primero hasta el segundo número con incrementos de 2:")
for i in range(num1, num2, 2):
    print(i)
print("Fin del ciclo\n")

# ---------------------------
# 4. RECORRER UNA PALABRA O EMPRESA
# ---------------------------
empresa = input("Digite el nombre de una empresa: ")
empresa = empresa.lower()

print("\nMostrando cada letra del nombre de la empresa:")
for character in empresa:
    print(character)

print("Fin del ciclo\n")
print("FIN")
