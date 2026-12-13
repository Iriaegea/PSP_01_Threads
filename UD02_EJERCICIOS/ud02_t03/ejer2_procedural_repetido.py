import threading
import time

import random



sem = threading.Semaphore(3)


def cliente(id_cliente):
    print(f"Esperando a que la cabina se libere...")
    with sem:
        
        tiempo = random.randint(2, 5)
        print(f"Ocupando la cabina durante {tiempo} segundos")
        time.sleep(tiempo)
        print(f"Liberando la cabina...")

if __name__ == "__main__":
    hilos = [threading.Thread(target=cliente, args=(n+1)) for n in range(8)]

    for hilo in hilos:
        hilo.start()


    for hilo in hilos:
        hilo.join()
        


