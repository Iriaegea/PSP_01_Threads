import threading
import time
import random


meses = ('enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre')

class Cuenta:
        def __init__(self, saldo = 0):
            self.__saldo = saldo
            self.__candado = threading.Lock() #se oculta el candado pero lo puedo manipular

        def retirar(self, cantidad):
            with self.__candado:
                self.__saldo = self.__saldo - cantidad
                return self.__saldo


        def ingresar(self, cantidad):
                with self.__candado:
                        self.__saldo = self.__saldo + cantidad

        @property
        def saldo(self):
              return self.__saldo





class Persona(threading.Thread):
        def __init__(self, nombre, cuenta, gastos_fijos):
          super().__init__()
          self.__nombre = nombre
          self.__cuenta = cuenta
          self.__gastos_fijos = gastos_fijos

        def run(self):
              for m in meses:
                    print(f"Mes: {m} Saldo actual: {self.__cuenta.saldo}")
                    time.sleep(random.uniform(0.2, 0.8))
                    if self.__gastos_fijos <= self.__cuenta.saldo:
                          saldo_actrualizado_info = self.__cuenta.retirar(self.__gastos_fijos) #hay q guardarlo en una variable pq si no puede variar entre q lo vuelves a consultar
                          print(f"{self.__nombre} retiró {self.__gastos_fijos}, saldo actual {saldo_actrualizado_info}")
              




if __name__ == "__main__":
      cuenta_corriente = Cuenta(10000)
      tacanho = Persona('Tacanho', cuenta_corriente, 100)
      piranha = Persona('Piranha', cuenta_corriente, 500)

      tacanho.start()
      piranha.start()
      tacanho.join()
      piranha.join()

      print(f"Estado final de la cuenta {cuenta_corriente.saldo}")
      

