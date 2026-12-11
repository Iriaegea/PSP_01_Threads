import threading


int contador = 0

class MiHilo(threading.Thread):
    def __init__(self, texto):
        super().__init__()

    def run(self):
        global contador
        print(f"{contador+=1} :{texto}")


if __name__ == "__main__":
    global contador
    hilo1 = MiHilo("SI")
    hilo2 = miHilo("NO")


    hilo1.start()
    hilo2.start()



    hilo1.join()
    hilo2.join()

