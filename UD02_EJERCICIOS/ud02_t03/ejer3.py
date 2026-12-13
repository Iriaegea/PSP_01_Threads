import threading
import time

evento = threading.Event()



def corredor():
    print("Esperando a que el juez empiece la carrera...")
    evento.wait()
def juez():
    print("Esperando 5 segundos antes de iniciar la carrera: ")
    time.sleep(5)
    evento.set()







if __name__ == "__main__":
    
    corredores = [threading.Thread(target= corredor) for n in range(5)]

    for c in corredores:
        c.start()
    
    juez()


    for c in corredores:
        c.join()