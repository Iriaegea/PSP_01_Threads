import threading
import time
import random

class MiHilo(threading.Thread):
    def __init__(self, nombre):
        super().__init__()
        self.nombre = nombre

    def run(self):

        try:
            tiempo = random.randint(1,5)
            print(f"El hilo {self.nombre} dormirá {tiempo} segundos")
            time.sleep(tiempo)
        except Exception:
            print(f"Error")

        print(f"{self.nombre} despertó")


if __name__ == "__main__":
    hilos = []



    for n in range (3):
        hilo = MiHilo(f"hilo{n+1}")
        hilos.append(hilo)

    for h in hilos:
        h.start()

    for h in hilos:
        h.join()
        

    


   



