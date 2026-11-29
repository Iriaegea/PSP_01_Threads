#Crea 	un programa que calcule el factorial y un número de la sucesión de  Fibonacci. 	
#Cada uno de los cálculos tiene que ser realizado por un hilo  independiente. 
#Las clases que implementen cada hilo tienen que llamarse Factorial y Fibonacci. 
#Implementar la solución heredando de threading.Thread y creando métodos target:
#Recuerda que factorial(0)=1 y para todo n>0, factorial(n)=n*factorial(n-1).
#Recuerda que fib(0)=0, fib(1)=1 y para todo n>1, fib(n)=fib(n-1)+fib(n-2).



import threading


resultado = 1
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







    