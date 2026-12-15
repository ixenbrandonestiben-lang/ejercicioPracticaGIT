from decimal import Decimal, InvalidOperation


class Cajero:
    def __init__(self, saldo_inicial=Decimal("1000.00")):
        self.saldo = Decimal(saldo_inicial)
        if self.saldo < 0:
            raise ValueError("El saldo inicial no puede ser negativo.")

    def depositar(self, cantidad):
        monto = self._validar_cantidad(cantidad)
        self.saldo += monto
        return self.saldo

    def retirar(self, cantidad):
        monto = self._validar_cantidad(cantidad)
        if monto > self.saldo:
            raise ValueError("Saldo insuficiente.")
        self.saldo -= monto
        return self.saldo

    def _validar_cantidad(self, cantidad):
        try:
            monto = Decimal(cantidad)
        except (InvalidOperation, TypeError, ValueError) as error:
            raise ValueError("Ingresa una cantidad numérica válida.") from error
        if not monto.is_finite() or monto <= 0:
            raise ValueError("La cantidad debe ser un número positivo y finito.")
        return monto


def main(input_fn=input, print_fn=print):
    cajero = Cajero()
    acciones = {
        "1": ("Retirar dinero", cajero.retirar),
        "2": ("Depositar dinero", cajero.depositar),
    }

    while True:
        print_fn("\nCajero automático")
        print_fn("1. Retirar dinero")
        print_fn("2. Depositar dinero")
        print_fn("3. Consultar saldo")
        print_fn("4. Salir")
        opcion = input_fn("Selecciona una opción: ").strip()

        if opcion == "3":
            print_fn(f"Saldo actual: ${cajero.saldo:.2f}")
            continue
        if opcion == "4":
            print_fn("Gracias por usar el cajero.")
            return
        if opcion not in acciones:
            print_fn("Opción inválida. Elige un número del 1 al 4.")
            continue

        nombre, accion = acciones[opcion]
        try:
            cantidad = input_fn("Cantidad: ")
            nuevo_saldo = accion(cantidad)
            print_fn(f"{nombre} correctamente. Saldo actual: ${nuevo_saldo:.2f}")
        except ValueError as error:
            print_fn(f"Error: {error}")


if __name__ == "__main__":
    main()
