#Utilizando la clase creada en el ejercicio anterior, crea 5 hilos a partir de esta, almacénalos en una lista,
# cambiales su nombre por miHilo-n, lánzalos y finalmente espera por ellos desde el hilo principal utilizando 
#el método join(). Mide el tiempo total de ejecución del programa.

import threading
import time

#el id no hace falta
class miHilo(threading.Thread):
    def __init__(self, nombre):
        super().__init__(name=nombre)  #si hay que trabajar con el nombre se pone por ahí
    def run(self):
        print(f"Ejecutando el hilo{self.name}...")
        for i in range(1, 101):
            print(f"Valor desde el hilo {self.name} con identificador {self.ident}: {i}")
            time.sleep(0.1)


if __name__ == "__main__":
    inicio = time.perf_counter()
    listaHilos =[]

    for n in range(1, 6):
        listaHilos.append(miHilo(f"miHilo-{n}"))

   
    for h in listaHilos:
        h.start()

    for h in listaHilos:
        hilo1.join() 



    fin = time.perf_counter()

    print(f"Tiempo total : {fin-inicio}s")          
            