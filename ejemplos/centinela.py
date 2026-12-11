#ESTE ENTRA
#SE PONEN TANTOS CENTINELAS COMO CONSUMIDORES (el productor le tiene q poner un centinela a cada consumidor, para que sepan cuando parar pq usan un while true)

import threading
import time
import random
import queue # ¡Importante! La solución elegante

# La clase Queue gestiona la capacidad, el lock y las condiciones internamente
BUFFER_SIZE = 5
cola_segura = queue.Queue(maxsize=BUFFER_SIZE) 

# Señal para indicar a los consumidores que el productor ha terminado
SENTINELA = None

def productor_queue():
    for i in range(1, 15):
        time.sleep(random.uniform(0.1, 0.5)) 
        elemento = f"Tarea_{i}"
        
        # put() se bloquea automáticamente si la cola está llena (maxsize)
        cola_segura.put(elemento)
        print(f"[Productor Q]  Producido: {elemento}. Tamaño actual: {cola_segura.qsize()}")
        
    # Colocar la señal de terminación (SENTINELA) para que el consumidor sepa cuándo parar
    cola_segura.put(SENTINELA) 

def consumidor_queue(id_cons):
    while True:
        # get() se bloquea automáticamente si la cola está vacía
        elemento = cola_segura.get()
        
        if elemento is SENTINELA:
            # Encontrada la señal de terminación. 
            # Es vital devolverla a la cola para que otros consumidores la vean y salgan.
            cola_segura.put(SENTINELA) 
            break
            
        print(f"[Consumidor Q {id_cons}] Procesando: {elemento}")
        time.sleep(random.uniform(0.5, 1.5))
        
        # Indica que la tarea ha sido procesada (necesario para cola.join())
        cola_segura.task_done() 

if __name__ == "__main__":
    h_prod = threading.Thread(target=productor_queue, name="Prod")
    h_cons1 = threading.Thread(target=consumidor_queue, args=(1,), name="Cons1")
    h_cons2 = threading.Thread(target=consumidor_queue, args=(2,), name="Cons2")
    
    h_prod.start()
    h_cons1.start()
    h_cons2.start()
    
    # Esto espera a que el productor termine
    h_prod.join() 
    
    # Esto espera a que todos los elementos *insertados* hayan llamado a task_done().
    # Es la forma más limpia de esperar el fin de la producción y el consumo.
    # cola_segura.join() # Se puede usar alternativamente, pero requiere que el productor sepa el número de tareas.

    h_cons1.join()
    h_cons2.join()
    
    print("\n[Principal] Proceso Productor-Consumidor finalizado.")