import threading
import time



class MiHilo(threading.Thread):
    def __init__(self, nombre):
        super().__init__()
        self.nombre =nombre

    def run(self):
        for n in range(100):
            time.sleep(0.1)
            print(f"hilo: {self.nombre}, id: {self.ident} numero: {n+1}")



if __name__ == "__main__":
    inicio = time.perf_counter()

    hilo= MiHilo("Zeus")


    hilo.start()


    hilo.join()

    fin = time.perf_counter()


    print(f"Tiempo que ha tardado: {fin-inicio}")