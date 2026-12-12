import threading



class MiHilo(threading.Thread):
    def __init__(self, inicio, fin, nombre):
        super().__init__()
        self.inicio = inicio
        self.fin = fin
        self.nombre = nombre


    def run(self):

        print(f"Empieza el hilo {self.nombre}")
        for n in range (self.inicio, self.fin):
            print(f"{self.nombre}: {n}")

if __name__ == "__main__":
    hilo1 = MiHilo(1, 11, "h1")
    hilo2 = MiHilo(20, 31, "h2")

    hilo1.start()
    hilo2.start()

    print("Hilos inicializados...")
    hilo1.join()
    hilo2.join()




