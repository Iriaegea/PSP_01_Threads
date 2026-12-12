import threading
import time


class MiHilo(threading.Thread):
    def __init__(self):
        super().__init__()

    def run(self):
        try:
            time.sleep(2) #se multiplica por mil

        except Exception:
            print("Error")



if __name__ == "__main__":
    hilo = MiHilo()

    print(f"Hilo antes de ejecutarse: {hilo.is_alive()}")

    hilo.start()
    print(f"Hilo durante ejecución: {hilo.is_alive()}")
    hilo.join()

    print(f"Hilo después de ejecución: {hilo.is_alive()}")

    