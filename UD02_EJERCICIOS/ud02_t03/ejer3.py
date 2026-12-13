import threading
import time

evento = threading.Event()



def corredor(id):
    print(f"Corredor {id} esperando a que el juez empiece la carrera...")
    evento.wait()
    print(f"Corredor {id} Ha empezado a correr")
    print(f"Corredor {id} ha terminado de correr")

def juez():
    print("Esperando 5 segundos antes de iniciar la carrera: ")
    time.sleep(5)
    evento.set()







if __name__ == "__main__":
    
    corredores = [threading.Thread(target= corredor, args=(n,)) for n in range(5)]

    for c in corredores:
        c.start()
    
    juez()


    for c in corredores:
        c.join()

    print(f"Todos los corredores han terminado...")