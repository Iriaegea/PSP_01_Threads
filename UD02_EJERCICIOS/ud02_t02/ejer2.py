
#Crea 3 hilos que se dormirán un tiempo comprendido entre 0 y 10 segundos (tiempo calculado aleatoriamente.
#El método run() mostrará un mensaje similar a:
#El hiloX va a estar dormido durante 7675 milisegundos.
#luego lo dormiremos (esto deberá estar incluido en un bloque try {} catch, atrapar una excepción
#Y finalmente indicaremos: hiloX1 ha despertado
#El tiempo que estará dormido el hilo lo calcularemos en el constructor.
#Cuando lo ejecutes comprueba que los hilos van despertando poco a poco




import threading
import time
import random


# usar time.perf_counter()
inicio = 0
class miHilo(threading.Thread):
    def __init__(self, nombre):
        super().__init__()
        self.nombre = nombre

    def run(self):
        try:
            milisg = randomz(0, 10_000)
            print(f"El hilo {self.nombre} va a estar dormido durante {milisg} milisegundos")
            time.sleep(milisg)
        except  Exception:
            print("Error")

        print(f"Hilo {self.nombre} ha despertado")

        

       


if __name__ == "__main__":
    hilo1 = miHilo("hilo1")
    hilo2 = miHilo("hilo2")
    hilo3 = miHilo("hilo3")

    print(f"Iniciando subprocesos...")
    hilo1.run()
    hilo2.run()
    hilo3.run()

    hilo1.join()
    print(f"Hilo 1 ha terminado")
    hilo2.join()
    print(f"Hilo 2 ha terminado")
    hilo3.join()
    print(f"Hilo 3 ha terminado")
   




