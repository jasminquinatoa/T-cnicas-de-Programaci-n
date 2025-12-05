# ================================
#   EJEMPLOS DE TÉCNNICAS DE PROGRAMACIÓN
#   Hecho por:Jasmin Quinatoa
# ================================

# ================================
#        1. ABSTRACCIÓN
# ================================
# Clase sencilla que muestra un ejemplo claro de abstracción:
# solo incluye lo esencial de un vehículo.

class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def descripcion(self):
        return f"Vehículo marca {self.marca}, modelo {self.modelo}"


# ================================
#        2. ENCAPSULACIÓN
# ================================
# Uso de atributos privados para proteger el saldo de la cuenta.

class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.__saldo = saldo  # atributo privado

    def depositar(self, monto):
        if monto > 0:
            self.__saldo += monto

    def retirar(self, monto):
        if 0 < monto <= self.__saldo:
            self.__saldo -= monto

    def mostrar_saldo(self):
        return f"Saldo actual de {self.titular}: ${self.__saldo}"


# ================================
#        3. HERENCIA
# ================================
# Clase padre Animal y clases hijas que heredan y modifican el método hablar.

class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def hablar(self):
        return "El animal hace un sonido."


class Perro(Animal):
    def hablar(self):
        return "Guau guau!"


class Gato(Animal):
    def hablar(self):
        return "Miau!"


class Pato(Animal):
    def hablar(self):
        return "Cuack cuack!"


# ================================
#        4. POLIMORFISMO
# ================================
# Misma función para distintos tipos de animales → cada uno responde diferente.

def mostrar_sonido(animal):
    print(f"{animal.nombre} dice: {animal.hablar()}")


# ================================
#        EJECUCIÓN DEL PROGRAMA
# ================================

if __name__ == "__main__":

    print("======== ABSTRACCIÓN ========")
    carro = Vehiculo("Toyota", "Corolla")
    print(carro.descripcion())

    print("\n======== ENCAPSULACIÓN ========")
    cuenta = CuentaBancaria("Jasmin", 100)
    cuenta.depositar(50)
    cuenta.retirar(30)
    print(cuenta.mostrar_saldo())

    print("\n======== HERENCIA Y POLIMORFISMO ========")
    animales = [
        Perro("Boby"),
        Gato("Pepe"),
        Pato("Juan")
    ]

    for animal in animales:
        mostrar_sonido(animal)