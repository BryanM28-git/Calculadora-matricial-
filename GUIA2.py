import random

class OperacionesMatrices:

    def leer_matriz(self, filas, columnas):
        matriz = []
        for i in range(filas):
            fila = [] 
            for j in range(columnas):
                fila.append(random.randint(1, 9))  # Añadimos elementos a la fila
            matriz.append(fila)  # Añadimos la fila completa a la matriz
            
        for fila in matriz:
            print(fila)
        
        return matriz

    def suma_matrices(self):
        filas = int(input("Filas: "))
        columnas = int(input("Columnas: "))

        print("\nMatriz A")
        A = self.leer_matriz(filas, columnas)

        print("\nMatriz B")
        B = self.leer_matriz(filas, columnas)

        resultado = []

        for i in range(filas):
            fila = []
            for j in range(columnas):
                fila.append(A[i][j] + B[i][j])
            resultado.append(fila)

        print("\nResultado:")
        for fila in resultado:
            print(fila)
            print(A)
            print(B)


    def producto_matrices(self):
        f1 = int(input("Filas de A: "))
        c1 = int(input("Columnas de A: "))
        f2 = int(input("Filas de B: "))
        c2 = int(input("Columnas de B: "))

        if c1 != f2:
            print("No se pueden multiplicar.")
            return

        print("\nMatriz A")
        A = self.leer_matriz(f1, c1)

        print("\nMatriz B")
        B = self.leer_matriz(f2, c2)

        resultado = [[0]*c2 for _ in range(f1)]

        for i in range(f1):
            for j in range(c2):
                for k in range(c1):
                    resultado[i][j] += A[i][k] * B[k][j]

        print("\nResultado:")
        for fila in resultado:
            print(fila)
            print(A)
            print(B)


    def inversa_2x2(self):
        print("Ingrese matriz 2x2")
        A = self.leer_matriz(2, 2)

        det = A[0][0]*A[1][1] - A[0][1]*A[1][0]

        if det == 0:
            print("No tiene inversa.")
            return

        inversa = [
            [ A[1][1]/det, -A[0][1]/det],
            [-A[1][0]/det,  A[0][0]/det]
        ]

        print("\nInversa:")
        for fila in inversa:
            print(fila)
            print(A)


    def matriz_por_vector(self):
        filas = int(input("Filas de la matriz: "))
        columnas = int(input("Columnas: "))

        print("\nMatriz")
        A = self.leer_matriz(filas, columnas)

        vector = []
        print("\nVector")
        for i in range(columnas):
            valor = float(input(f"Ingrese v[{i}]: "))
            vector.append(valor)

        resultado = [0]*filas

        for i in range(filas):
            for j in range(columnas):
                resultado[i] += A[i][j] * vector[j]

        print("\nResultado:")
        print(resultado)
        print(A)
        print(valor)