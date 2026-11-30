#Crea un programa que calcule los factoriales del 5 al 9 modificando la clase Factorial del ejercicio anterior,
#para que se visualicen los mensajes: 	empieza el proceso … cálculo del factorial de: XX 	
#acabó el proceso ….. el factorial de: XX es XXXX 	


import threading



class Factorial(threading.Thread):
    global resultadoFact 
    def __init__(self, numero):
        super().__init__()
        self.numero = numero

    def run(self):
        global resultadoFact

        resultado = 1
        for n in range(1, self.numero + 1):
            resultado *= n

        resultadoFact = resultado
            
                 
            
              
       
        

class Fibonacci(threading.Thread):
    def __init__(self, numero):
            super().__init__()
            self.numero = numero
    
    def run(self):
        anterior = 0
        actual = 1
        resultado = 0
        if self.numero == 0:
            print(f"fib({self.numero}) = 0")
        if self.numero == 1:
            print(f"fib({self.numero}) = 1")
        
        for n in range(self.numero-1):
            resultado = anterior + actual
            anterior = actual
            actual = resultado
        
        print(f"fib({self.numero}) = {resultado}")

    
            


        




if __name__ == "__main__":

    for n in range(5, 10):
        calculo = Factorial(n)
        print(f"Iniciando el proceso...")
        print(f"Cálculo del factorial de: {n}")
        calculo.start()
        print(f"El factorial de: {n} es {resultadoFact} ")
        calculo.join()
        print(f"Proceso terminado")

    



   






    