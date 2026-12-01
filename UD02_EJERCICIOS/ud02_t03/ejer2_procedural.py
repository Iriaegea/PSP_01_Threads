import random
import threading
import time

cabinas = Semaphore(3)


def cliente(id_cliente):
    print(f"Cliente {id_cliente} espera una cabina")
    with cabinas:
        segundos = random.randint(2, 5)
        print(f"Cliente {id_cliente} entra durante {segundos} segundos")
        