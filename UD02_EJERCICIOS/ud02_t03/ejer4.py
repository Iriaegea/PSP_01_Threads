import threading
import time


evento = threading.Event()

def ejecutar_backup():

    print(f"backup realizado")
    evento.set()


def trabajo_en_curso():
    print(f"Esperando a poder empeza el trabajo")
    evento.wait()
    time.sleep(15)
    print(f"trabajo terminado")




if __name__ == "__main__":
    temp= threading.Timer(10, ejecutar_backup)

    hilo = threading.Thread(target=trabajo_en_curso)
    hilo.start()

    
    print(f"El temporizador va a empezar, durará {temp.interval} segundos")
    temp.start()


    hilo.join()
    temp.join()


    
