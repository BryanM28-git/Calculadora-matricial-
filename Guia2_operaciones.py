from GUIA2 import OperacionesMatrices
class Ordenamientos:

    def generar_lista(self):
        n = int(input("Cantidad de números: "))
        lista = []

        for i in range(n):
            num = random.uniform(0,100)
            lista.append(num)

        print("\nLista generada:")
        print(lista)

        return lista


    def burbuja(self):
        A = self.generar_lista()
        n = len(A)

        for j in range(n-1):
            for i in range(n-j-1):
                if A[i] > A[i+1]:
                    A[i], A[i+1] = A[i+1], A[i]

        print("\nLista ordenada (Burbuja):")
        print(A)


    def insercion(self):
        A = self.generar_lista()
        n = len(A)

        for j in range(1,n):
            key = A[j]
            i = j-1

            while i >= 0 and A[i] > key:
                A[i+1] = A[i]
                i -= 1

            A[i+1] = key

        print("\nLista ordenada (Inserción):")
        print(A)


    def seleccion(self):
        A = self.generar_lista()
        n = len(A)

        for i in range(n-1):
            minimo = i

            for j in range(i+1,n):
                if A[j] < A[minimo]:
                    minimo = j

            A[i], A[minimo] = A[minimo], A[i]

        print("\nLista ordenada (Selección):")
        print(A)


    def merge(self, A):
        if len(A) > 1:

            mitad = len(A)//2
            izquierda = A[:mitad]
            derecha = A[mitad:]

            self.merge(izquierda)
            self.merge(derecha)

            i=j=k=0

            while i < len(izquierda) and j < len(derecha):
                if izquierda[i] <= derecha[j]:
                    A[k] = izquierda[i]
                    i+=1
                else:
                    A[k] = derecha[j]
                    j+=1
                k+=1

            while i < len(izquierda):
                A[k] = izquierda[i]
                i+=1
                k+=1

            while j < len(derecha):
                A[k] = derecha[j]
                j+=1
                k+=1


    def mergesort(self):
        A = self.generar_lista()
        self.merge(A)

        print("\nLista ordenada (MergeSort):")
        print(A)


    def sort_python(self):
        A = self.generar_lista()
        A.sort()

        print("\nLista ordenada (sort de Python):")
        print(A)



    