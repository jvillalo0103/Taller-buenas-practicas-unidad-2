# Nombre: Jose Andres Villalobos
# Descripción: Proyecto de operaciones matemáticas básicas para taller de Git y Python.

def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: División por cero"
    return a / b

def potencia(a, b):
    return a ** b

def modulo(a, b):
    if b == 0:
        return "Error: Módulo por cero"
    return a % b

if __name__ == "__main__":
    print("Suma 2 + 3:", suma(2, 3))
    print("Resta 5 - 2:", resta(5, 2))
    print("Multiplicar 3 x 4:", multiplicar(3, 4))
    print("Dividir 10 / 2:", dividir(10, 2))
    print("Dividir 10 / 0:", dividir(10, 0))
    print("Potencia 2 ^ 3:", potencia(2, 3))
    print("Módulo 10 % 3:", modulo(10, 3))
    print("Módulo 10 % 0:", modulo(10, 0))