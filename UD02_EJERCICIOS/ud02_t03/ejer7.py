import threading
import random
import time





barrera = threading.Barrier(5)



def desarrollador(nombre):
    print(f"El desarrollador {nombre} va a empezar a codificar")
    tiempo  =random.randint(3,8)
    time.sleep(tiempo)
   
    try:
        print(f"El desarrollador {nombre} ha terminado de codificar y va a esperar a los demás")
        barrera.wait()
    except threading.BrokenBarrierError:
        print(f"Error")
        return
    
    print(f"Reunion de integracion")
    time.sleep(3)

if __name__ == "__main__":
    desarrolladores = [threading.Thread(target=desarrollador, args=(n+1,)) for n in range(5)]
    for d in desarrolladores:
        d.start()
    for d in desarrolladores:
        d.join()

    print(f"Pograma terminado...")    

    

