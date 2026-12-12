import threading
import time



saldo_actual = 2000


class MiHilo(threading.Thread):
    def __init__(self):
        super().__init__()

    def run(self):
        

