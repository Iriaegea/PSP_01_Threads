import threading
import time
import random

saldo_actual = 2000
lock = threading.Lock()


def retirar(cantidad, nombre):
    global saldo_actual
    tiempo = random.randint(1,5)
    
    
    
    for _ in range(5):
        with lock:
            saldo_para_cambiar = saldo_actual
            time.sleep(tiempo)
            print(f"{nombre} va a retirar {cantidad}")
            saldo_para_cambiar = saldo_para_cambiar - cantidad

            saldo_actual = saldo_para_cambiar
            print(f"{nombre} ya terminó de retirar, quedan {saldo_actual} euros")










if __name__ == "__main__":
    hilo = threading.Thread(target= retirar, args=(300, "Iria"))
    hilo2 = threading.Thread(target=retirar, args=(100, "Otra persona"))




    hilo.start()
    hilo2.start()
    hilo.join()
    hilo2.join()