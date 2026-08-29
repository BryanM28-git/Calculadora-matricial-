import random

class Ordenamientos:
    def __init__(self):
        self.n = 0
        self.lista = []
        self.resultado = []

    def get_resultado(self):
        return self.resultado
        
    def get_lista_original(self):
        return self.lista

    def generar_lista(self):
        self.lista = []
        for i in range(self.n):
            self.lista.append(round(random.uniform(0, 100), 2))

    def burbuja(self):
        self.resultado = self.lista[:] 
        n = len(self.resultado)
        for j in range(n-1):
            for i in range(n-j-1):
                if self.resultado[i] > self.resultado[i+1]:
                    self.resultado[i], self.resultado[i+1] = self.resultado[i+1], self.resultado[i]

    def insercion(self):
        self.resultado = self.lista[:]
        n = len(self.resultado)
        for j in range(1, n):
            key = self.resultado[j]
            i = j-1
            while i >= 0 and self.resultado[i] > key:
                self.resultado[i+1] = self.resultado[i]
                i -= 1
            self.resultado[i+1] = key

    def seleccion(self):
        self.resultado = self.lista[:]
        n = len(self.resultado)
        for i in range(n-1):
            minimo = i
            for j in range(i+1, n):
                if self.resultado[j] < self.resultado[minimo]:
                    minimo = j
            self.resultado[i], self.resultado[minimo] = self.resultado[minimo], self.resultado[i]

    def mergesort(self):
        def _merge_recursivo(arr):
            if len(arr) > 1:
                mitad = len(arr)//2
                izq = arr[:mitad]
                der = arr[mitad:]

                _merge_recursivo(izq)
                _merge_recursivo(der)

                i = j = k = 0
                while i < len(izq) and j < len(der):
                    if izq[i] <= der[j]:
                        arr[k] = izq[i]
                        i += 1
                    else:
                        arr[k] = der[j]
                        j += 1
                    k += 1

                while i < len(izq):
                    arr[k] = izq[i]
                    i += 1
                    k += 1

                while j < len(der):
                    arr[k] = der[j]
                    j += 1
                    k += 1

        self.resultado = self.lista[:]
        _merge_recursivo(self.resultado)

    def sort_python(self):
        self.resultado = self.lista[:]
        self.resultado.sort()
