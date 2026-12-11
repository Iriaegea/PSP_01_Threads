import threading






class MiHilo(threading.Thread):
    def __init__(self, palabra):
        super().__init__()
        self.palabra = palabra

    def run(self):
        for _ in range(30):
            print(palabra)



if __name__ == "__main__":

    hiloA = MiHilo("NO")
    hiloB= MiHilo("SI")


    hiloA.start()
    hiloB.start()



    hiloA.join()
    hiloB.join()



