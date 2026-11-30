import threading

class retirar(threading.Thread):
    def __init__(self, cantidad, nombre):
            super().__init__()
            self.cantidad = cantidad
            self.nombre = nombre
    def run():
          global saldo_actual
          saldo_actual = 0
            

if __name__ == "__main__":
      

