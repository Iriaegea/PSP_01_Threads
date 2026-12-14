import threading

barrera = threading.Barrier(3)
evento = threading.Event()
def satelite(nombre):
    evento.wait()
    print(f"{nombre} Reporta su estado...")
    print(f"Esperando a los otros...")
    barrera.wait()
    print(f"{nombre} ya se puede lanzar")
    #poner el timer aqui (y su join tmbn)
   


def ordenRastreo():
    print(f"Orden de rastreo recibida")
    evento.set()




if __name__ == "__main__":
    temp = threading.Timer(10, ordenRastreo)
    satelites = [threading.Thread(target=(satelite), args=(f"SAT-{n}",)) for n in range(3)]
    
    for s in satelites:
        s.start()

   
    
    print(f"Esperando a la orden de rastreo...")
    temp.start()


    for s in satelites:
        s.join()

    temp.join()




