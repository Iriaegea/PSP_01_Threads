import threading
import time
import random

saldo_actual = 2000
#guardar en variable temporal, esperar con sleep y modificar con lo q tengo en la var tempòral

candado = threading.Lock()

def retirar(cantidad, nombre):
    global saldo_actual

    with candado:
         for n in range(5):
                print(f"Persona {nombre}")
                print(f"Saldo antes de sacar el dinero: {saldo_actual}")
                saldo_temporal = saldo_actual
                time.sleep(random.uniform(0.1, 0.5))
                saldo_actual = saldo_temporal - cantidad
                print(f"Retirada nº{n+1} terminada. Se han retirado {cantidad} euros. Saldo actual de {saldo_actual}")
                
            

    
   

    





if __name__ == "__main__":

    t1 = threading.Thread(target=retirar, args=[300, "persona1"])
    print(f"Persona 1 está retirando dinero ....")
    t1.start()

    t2 = threading.Thread(target=retirar, args=[100, "persona2"])
    print(f"Persona 2 está retirando dinero ....")
    t2.start()

    t1.join()
    print(f"t1 ha terminado de retirar dinero.")



    t2.join()
    print("t2 ha terminado de retirar dinero.")

    print(f"Saldo al final: {saldo_actual}")

    #deberian quedar 0  pero quedan más pq leen el dinero q queda y lo actualizan a la vez, entonces un hilo lo guarda antes de que el otro pueda registrar los cambios q ya hizo

