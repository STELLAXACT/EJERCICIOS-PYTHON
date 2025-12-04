# Inicio de Bienvenida
print("Hola, bienvenido a este programa")

# Pedir el nombre del usuario
x = input("¿Cómo te llamas? ")

print("Bienvenido " + x)
print(x + ", esto es una pequeña encuesta. Dependiendo de cuántos celulares tengas, se te dará una cifra de 3 números.")
print("Con estos números podrás participar en un sorteo.")

# Pedir la cantidad de celulares
y = input("¿Cuántos celulares tienes? ")
print(y + "?")
y = int(y)

# Asignar número basado en la cantidad de celulares
if y < 5:
    print("Tu número será 482")
    numero_asignado = 482
else:
    print("Tu número será 515")
    numero_asignado = 515

ut = input("Presiona Enter para ver los números ganadores...")

# Lista de números ganadores
numerosGanadores = [524, 515, 553, 153, 743, 838, 123]

# Mostrar los números ganadores
print("\nNúmeros ganadores:")
for d in numerosGanadores:
    print(d)

# Comprobar si el número asignado está en la lista de ganadores
if numero_asignado in numerosGanadores:
    print(f"¡Felicidades, {x}! Ganaste con el número {numero_asignado}.")
else:
    print(f"Lo siento, {x}. No ganaste esta vez. Tu número fue {numero_asignado}.")
