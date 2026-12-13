import threading
import time
import random


class Cabina():
    def __init__(self):
        super().__init__()
        self.sem = threading.Semaphore(3)


    def usarCabina(self, persona_id):
        print(f"La persona {persona_id} está esperando para usar la cabina")
        with self.sem:
            tiempo = random.randint(1,5)
            print(f"La persona {persona_id} va a usar la cabina {tiempo} segundos")
            time.sleep(tiempo)
            print(f"La persona {persona_id} ha terminado de usar la cabina")
            



class Persona(threading.Thread):
    def __init__(self, persona_id, cabina):
        super().__init__()
        self.persona_id = persona_id
        self.cabina = cabina


    def run(self):
        self.cabina.usarCabina(self.persona_id)


       

    


if __name__ == "__main__":
    personas= []
    cabina = Cabina()


    for n in range(8):
        persona = Persona(n+1, cabina)
        personas.append(persona)
    


    for p in personas:
        p.start()

    for p in personas:
        p.join() 


    



