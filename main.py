def menu():
#cajero aoutomatico 
    print("    Bienvenido al cajero automatico")
    print("1. Retirar dinero")
    print("2. Depositar dinero")
    print("3. Consultar saldo")
    print("4. Salir")
    print(input("Seleccione una opcion: "))

saldo = 1000
    
def retirar():
    print("Retirar dinero")
    print("Ingrese la cantidad a retirar: ")
    cantidad = int(input())
    if cantidad > saldo:
        print("No tienes suficiente saldo")
    else:
        saldo -= cantidad
        print("Has retirado: ", cantidad)
        print("Tu nuevo saldo es: ", saldo)
        
def depositar():
    print("Depositar dinero")
    print("Ingrese la cantidad a depositar: ")
    cantidad = int(input())
    saldo += cantidad
    print("Has depositado: ", cantidad)
    print("Tu nuevo saldo es: ", saldo)
    
def saldo():
    print("Consultar saldo")
    print("Tu saldo es: ", saldo)
    
while True:
    try
        opcion = int(input())
        if opcion == 1:
            retirar()
        elif opcion == 2:
            depositar()
        elif opcion == 3:
            saldo()
        elif opcion == 4:
            print("Gracias por usar el cajero automatico")
            break
        else:
            print("Opcion no valida")
    except ValueError:
        print("Por favor ingrese un numero valido") 