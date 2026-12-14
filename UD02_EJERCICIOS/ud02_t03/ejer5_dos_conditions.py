import threading

buffer = []
capacidad_buffer = 5
total_piezas = 10
candadoCompartido = threading.Lock()
condicionEnsamblador = threading.Condition(candadoCompartido)
condicionEmpaquetador = threading.Condition(candadoCompartido)

def ensamblador():
    for n in range(total_piezas):
        pieza = f"Pieza {n+1}"
        with condicionEnsamblador:
            while len(buffer) == capacidad_buffer:
                condicionEnsamblador.wait()
            buffer.append(pieza)
            print(f"Se ha añadido la pieza {pieza}")
            condicionEmpaquetador.notify()



def empaquetador():
    empaquetadas = 0

    while empaquetadas < total_piezas:
        with condicionEmpaquetador:
            while len(buffer) < 2:
                condicionEmpaquetador.wait()
            
            pieza1 = buffer.pop(0)
            pieza2=buffer.pop(0)
            empaquetadas += 2
            print(f"Empaquetadas: {pieza1} y {pieza2}. Almacén: {buffer}")

            condicionEnsamblador.notify_all()#SI HAY VARIOS CONDITION DA IGUAL SI PONGO ALL O SOLO 1, SI SOLO TENGO 1 HAY Q PONER ALL


if __name__ == "__main__":
    ens = threading.Thread(target=ensamblador)
    emp = threading.Thread(target=empaquetador)

    ens.start()
    emp.start()

    ens.join()
    emp.join()


