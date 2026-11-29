#Crea un hilo en cuyo método run() muestre los valores entre 1 y 100 acompañados del identificador del hilo y su nombre. 
#Introduce una espera de 0.1 segundo antes de imprimir cada número. Haz que el hilo principal espere por la finalización 
#del hilo secundario utilizando el método join(). Mide el tiempo total de ejecución del programa.



import threading
import time

#el id no hace falta
class miHilo(Thread.threading):
    def __init__(self, nombre):
        super().__init__(name=nombre)  #si hay que trabajar con el nombre se pone por ahí
    def run(self):
        print(f"Ejecutando el hilo{self.name}...")
        for i in range(1, 101):
            print(f"Valor desde el hilo {self.nombre} con identificador {self.ident}: {i}")
            time.sleep(0.1)


if __name__ == "__main__":
    inicio = time.perf_counter()
    hilo1 = miHilo("hilo1")

    hilo1.start()
    hilo1.join() 


    fin = time.perf_counter()

    print(f"Tiempo total : {fin-inicio}s")          
            


