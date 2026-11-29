#Crea un programa que calcule los factoriales del 5 al 9 modificando la clase Factorial del ejercicio anterior,
#para que se visualicen los mensajes: 	empieza el proceso … cálculo del factorial de: XX 	
#acabó el proceso ….. el factorial de: XX es XXXX 	


import threading



class Factorial(threading.Thread):
    def __init__(self, numero):
        super().__init__()
        self.numero = numero

    def run(self):

        resultado = 1
        for n in range(1, self.numero + 1):
            resultado *= n
        print(f"factorial({self.numero}) = {resultado}")
            
                 
            
              
       
        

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

    calculo1 = Factorial(10)
    calculo2 = Fibonacci(10)

    calculo1.start()
    calculo2.start()
    calculo1.join()
    calculo2.join()







    