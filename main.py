class Automovil:

    def __init__(auto, marca, modelo, velocidad):
        auto.marca = marca
        auto.modelo = modelo
        auto.velocidad = velocidad

    def acelerar(auto):
        auto.velocidad += 10
        print(f"El automóvil aceleró a {auto.velocidad} km/h")

    def mostrar_datos(auto):
        print(f"Marca: {auto.marca}")
        print(f"Modelo: {auto.modelo}")
        print(f"Velocidad: {auto.velocidad} km/h")


auto1 = Automovil("Kia", "Niro", 80)
auto2 = Automovil("Chevrolet", "Sail", 60)

print("Automóvil #1")
auto1.mostrar_datos()
auto1.acelerar()

print("\nAutomóvil #2")
auto2.mostrar_datos()
auto2.acelerar()
