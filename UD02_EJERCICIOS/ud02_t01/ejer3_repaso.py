import threading


contador = 0

class MiHilo(threading.Thread):
    def __init__(self, texto):
        super().__init__()
        self.texto= texto

    def run(self):
        global contador
        for _ in range (10):
            contador +=1
            print(f"{contador} :{self.texto}")


if __name__ == "__main__":
  
    hilo1 = MiHilo("SI")
    hilo2 = MiHilo("NO")


    hilo1.start()
    hilo2.start()



    hilo1.join()
    hilo2.join()

