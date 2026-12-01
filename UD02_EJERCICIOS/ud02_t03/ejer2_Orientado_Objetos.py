import threading
import time
import random


semaforo = threading.Semaphore(3)


class Cliente(threading.Thread):
    def __init__(self, id_cliente):
        super().__init__()
        self.id_cliente = id_cliente



    def run(self):
        print(f"{id_cliente} esperando a q se libere una cabina...")
        with semaforo:
            segundos = random.randint(2,5)
            print(f"{self.id_cliente} ha entrado durante {segundos}s.")
            time.sleep(segundos)
            print(f"{self.id_cliente} ha salido de la cabina")






if __name__ == "__main__":
    clientes = []
    for n in range(8):
        cliente = Cliente(n)
        clientes.append(cliente)
        cliente.start()


    for c in clientes:
        c.join()

    
