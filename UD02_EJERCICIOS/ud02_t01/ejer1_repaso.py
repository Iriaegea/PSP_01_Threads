import threading



class MiHilo(threading.Thread):
    def __init__(self):
        super().__init__()

    def run(self):
        for i in range (30):
            print("NO")



if __name__ == "__main__":


    hilo = MiHilo()
    hilo.start()
    for i in range (30):
        print("YES")

    hilo.join()