import threading
import queue

urls = [
    "https://portal.lunaria.example",
    "https://api.verdalia.example",
    "https://tienda.nubelia.example",
    "https://blog.solmarea.example",
    "https://docs.auroria.example",
    "https://cuentas.ventisca.example",
    "https://media.cobalto.example",
    "https://eventos.mirador.example",
    "https://ayuda.cedral.example",
    "https://datos.orbitana.example",
    "https://mapas.rioazul.example",
    "https://status.nebular.example",
    "https://dev.floraluz.example",
    "https://pruebas.castalia.example",
    "https://correo.altacima.example",
    "https://viajes.marfil.example",
    "https://recetas.monteclaro.example",
    "https://academia.brizna.example",
    "https://juegos.asteria.example",
    "https://fotos.pinaris.example",
    "https://reservas.lagoalto.example",
    "https://catalogo.esteluna.example",
    "https://clientes.doralia.example",
    "https://soporte.vellanor.example",
    "https://intranet.campoverde.example",
    "https://panel.rubicel.example",
    "https://noticias.arrecife.example",
    "https://radio.luzmarina.example",
    "https://biblioteca.umbralia.example",
    "https://clima.borealis.example",
    "https://seguridad.trigal.example",
    "https://ventas.ciruela.example",
    "https://proyectos.cuarzalia.example",
    "https://laboratorio.nacar.example",
    "https://archivo.piedralba.example",
    "https://comunidad.silvaria.example",
    "https://apps.mistralia.example",
    "https://pagos.rondamar.example",
    "https://red.calandria.example",
    "https://inversiones.limonar.example",
    "https://tiempo.alborada.example",
    "https://servicios.tamarindo.example",
    "https://formacion.valleverde.example",
    "https://mercado.olivaria.example",
    "https://prensa.rocablanca.example",
    "https://nube.azurina.example",
    "https://reservas.montelirio.example",
    "https://agenda.cieloclaro.example",
    "https://productos.deltaverde.example",
    "https://inicio.puertoluz.example",
]

lock = threading.Lock()
totalConsumidos = 0

cola_segura = queue.Queue(50)
SENTINELA = None
def hiloPrincipal():
    print(f"Hilo principal metiendo las urls en una cola segura")
    for n in range(50):
        cola_segura.put(urls[n])

    for n in range(3):
        cola_segura.put(SENTINELA)
   


def worker(id):
    global totalConsumidos

    
    while True:
        #bucle infinito
        
        url = cola_segura.get()
        with lock: 
            print(f"Trabajador {id} saca una url. Quedan {cola_segura.qsize()}")
            
            totalConsumidos += 1 

        if url is SENTINELA:
            #cola_segura.put(SENTINELA) si ya meto un centinela por cada trabajador no tengo q volver a meterlo
            cola_segura.task_done()
            break
        
        cola_segura.task_done()

if __name__ == "__main__":

    hilo_principal = threading.Thread(target=hiloPrincipal)
    trabajadores = [threading.Thread(target=worker, args=(n, )) for n in range(3)]

    hilo_principal.start()
    for t in trabajadores:
        t.start()

    hilo_principal.join()
    for t in trabajadores:
        t.join()

    print(f"Fin del programa...")
