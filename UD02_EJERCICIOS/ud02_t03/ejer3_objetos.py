import threading
import time




class Corredor(threading.Thread):
    def __init__(self, id, evento):
        super().__init__()
        self.id = id
        self.evento = evento


    def run(self):
        print(f"Corredor {self.id} listo para correr...")
        self.evento.wait()
        print(f"Corredor {self.id} ha empezado a correr")
        print(f"Corredor {self.id} ha terminado la carrera")



class Juez():
    def __init__(self, evento):
        super().__init__()
        self.evento = evento


    

    def empezarCarrera(self):
        print(f"Esperando 5 segundos antes de empezar la carrera...")
        time.sleep(5)
        print(f"Empieza la carrera!!!")
        self.evento.set()







if __name__ == "__main__":
    evento = threading.Event()
    juez = Juez(evento)
    
    corredores = []

    for n in range(5):
        corredor = Corredor(n, evento)
        corredores.append(corredor)

    for c in corredores:
        c.start()

    juez.empezarCarrera()
    for c in corredores:
        c.join()


    print(f"La carrera ha terminado")


