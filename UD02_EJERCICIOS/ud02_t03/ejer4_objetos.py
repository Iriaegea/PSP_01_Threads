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

    def ejecutar(self):

        print(f"Ejecutando tarea programada...")
        self.evento.set()









if __name__ == "__main__":
    
    evento = threading.Event()

    tarPrinc = TareaPrincipal(evento)
    temp = threading.Timer(10, tarPrinc.ejecutar)
    tarProg = TareaProgramada(evento)


    tarPrinc.start()
    temp.start()
    tarPrinc.join()
    temp.join()
