import threading
import time






class MiHilo(threading.Thread):
    def __init__(self, cantidad, cuenta):
        super().__init__()
        self.cantidad = cantidad
        self.cuenta = cuenta


    def run(self):
        
        for _ in range(5):
            self.cuenta.retirar(self.cantidad)

            


    


class Cuenta(threading.Thread):
    def __init__(self, saldo_total):
        super().__init__()
        self.saldo_total = saldo_total
        lock = threading.Lock()

    def retirar(self, cantidad):
        saldo_para_cambiar = self.saldo_total
        time.sleep(3)
        saldo_para_cambiar = saldo_para_cambiar - cantidad
        self.saldo_total = saldo_para_cambiar
    
    




if __name__ == "__main__":
    cuenta = Cuenta(2000)
    hilo1 = MiHilo(300, cuenta)
    hilo2 = MiHilo(100, cuenta)

    hilo1.start()
    hilo2.start()
    hilo1.join()
    hilo2.join()






