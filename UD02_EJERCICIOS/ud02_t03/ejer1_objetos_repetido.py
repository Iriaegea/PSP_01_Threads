import threading
import time






class MiHilo(threading.Thread):
    def __init__(self, cantidad, cuenta, nombre):
        super().__init__()
        self.cantidad = cantidad
        self.cuenta = cuenta
        self.nombre = nombre


    def run(self):
        
        for _ in range(5):
            self.cuenta.retirar(self.cantidad, self.nombre)

            


    


class Cuenta():
    def __init__(self, saldo_total):
        super().__init__()
        self.saldo_total = saldo_total
        self.lock = threading.Lock()

    def retirar(self, cantidad, nombre):
        with self.lock:
            saldo_para_cambiar = self.saldo_total
            print(f"Saldo total: {self.saldo_total}")
            time.sleep(3)
            print(f"{nombre} va a retirar {cantidad}")
            saldo_para_cambiar = saldo_para_cambiar - cantidad
            self.saldo_total = saldo_para_cambiar
            print(f"Saldo total: {self.saldo_total}")
    
    




if __name__ == "__main__":
    cuenta = Cuenta(2000)
    hilo1 = MiHilo(300, cuenta, "iira")
    hilo2 = MiHilo(100, cuenta, "otro")

    hilo1.start()
    hilo2.start()
    hilo1.join()
    hilo2.join()






