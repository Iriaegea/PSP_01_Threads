import threading
import time
import random
saldo_actual = 2000

def retirar(cantidad, nombre):
    global saldo_actual
    tiempo = randint(1,5)
    saldo_para_cambiar = saldo_actual
    time.sleep(tiempo)

    for _ in range(5):
        print(f"{nombre} va a retirar {cantidad}")
        saldo_para_cambiar = saldo_para_cambiar - cantidad


    saldo_actual = saldo_para_cambiar







if __name__ == "__main__":
    hilo = threading.Thread(target= retirar, args=(300, "Iria"))
    hilo2 = threading.Thread(target=retirar, args(100, "Otra persona"))