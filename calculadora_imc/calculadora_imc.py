class Entrada:
    def pedir_peso(self):
        while True:
            try:
                peso = float(input("Ingresa tu peso en kg: "))
                if peso > 0:
                    return peso
                print("El peso debe ser un numero positivo.")
            except ValueError:
                print("Debes ingresar un numero valido.")

    def pedir_altura(self):
        while True:
            try:
                altura = float(input("Ingresa tu altura en metros: "))
                if altura > 0:
                    return altura
                print("La altura debe ser un numero positivo.")
            except ValueError:
                print("Debes ingresar un numero valido.")


class Calculadora:
    def calcular(self, peso, altura):
        return peso / (altura ** 2)


class Clasificador:
    def calificar(self, imc):
        if imc < 18.5:
            return "Bajo peso"
        if imc < 25:
            return "Peso normal"
        if imc < 30:
            return "Sobrepeso"
        return "Obesidad"


class Presentador:
    def mostrar(self, imc, categoria):
        print(f"Tu IMC es: {imc:.2f}")
        print(f"Tu categoria es: {categoria}")


def main():
    entrada = Entrada()
    calculadora = Calculadora()
    clasificador = Clasificador()
    presentador = Presentador()

    peso = entrada.pedir_peso()
    altura = entrada.pedir_altura()

    imc = calculadora.calcular(peso, altura)
    categoria = clasificador.calificar(imc)
    presentador.mostrar(imc, categoria)


if __name__ == "__main__":
    main()


