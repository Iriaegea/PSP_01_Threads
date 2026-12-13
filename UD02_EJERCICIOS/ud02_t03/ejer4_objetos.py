import threading
import time


class TareaPrincipal(threading.Thread):
    def __init__(self, evento):
        super()__init__()
        self.evento=evento

    def run(self):

        print(f"Tarea principal espeando...")
        self.evento.wait()
        print(f"Ejecutando tarea principal")
        time.sleep(15)




class TareaProgramada():
    def __init__(self, evento):
        super().__init__()
        self.evento = evento

    def run(self):

        print(f"Ejecutando tarea programada...")
        self.evento.set()









if __name__ == "__main__":
    temp = threading.Timer(10, )
    evento = threading.Event()

    tarPrinc = TareaPrincipal(evento)
    tarProg = TareaProgramada(evento)

