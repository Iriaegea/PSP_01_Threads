#Crea 	un programa que calcule el factorial y un número de la sucesión de  Fibonacci. 	
#Cada uno de los cálculos tiene que ser realizado por un hilo  independiente. 
#Las clases que implementen cada hilo tienen que llamarse Factorial y Fibonacci. 
#Implementar la solución heredando de threading.Thread y creando métodos target:
#Recuerda que factorial(0)=1 y para todo n>0, factorial(n)=n*factorial(n-1).
#Recuerda que fib(0)=0, fib(1)=1 y para todo n>1, fib(n)=fib(n-1)+fib(n-2).



import threading


resultado = 1
class factorial(threading.Thread):
    def __init__(self, numero):
        super().__init__()
        self.numero = numero

    def run(self):
        
        if(numero == 0):
            print(f"factorial({self.numero}) = 1")
        else:
             print(f"factorial({self.numero}) = {self.numero* {factorial()} }")
    def factorial(self):
         global resultado
         arrayNumerosAnteriores = [num for num in range(1, self.numero-1)]
         arrayResultado= list(map(lambda n: n*self.numero, arrayNumerosAnteriores))

         for pos, n in enumerate(arrayResultado):

            if pos != len(arrayResultado):
                resultado = resultado * (n*(n+1))
            
                 
            
              
       
        

class fibonacci(threading.Thread):
    def __init__(self, numero):
            super().__init__()
            self.numero = numero
    
    def run(self):
        




if __name__ == "__main__":
    