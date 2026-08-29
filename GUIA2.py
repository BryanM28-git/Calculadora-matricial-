import random

class OperacionesMatrices:
    def __init__(self):
        self.matriz_A = []
        self.matriz_B = []
        self.vector = []
        self.resultado = []

    def get_resultado(self):
        return self.resultado
        
    def get_matriz_A(self):
        return self.matriz_A

    def get_matriz_B(self):
        return self.matriz_B
        
    def get_vector(self):
        return self.vector

    def suma_matrices(self):
        print("\n--- Dimensiones para Suma ---")
        filas = int(input("Filas: "))
        columnas = int(input("Columnas: "))
        
        self.matriz_A = [[random.randint(1, 9) for _ in range(columnas)] for _ in range(filas)]
        self.matriz_B = [[random.randint(1, 9) for _ in range(columnas)] for _ in range(filas)]

        self.resultado = []
        for i in range(filas):
            fila_res = []
            for j in range(columnas):
                fila_res.append(self.matriz_A[i][j] + self.matriz_B[i][j])
            self.resultado.append(fila_res)

    def producto_matrices(self):
        print("\n--- Dimensiones para Producto ---")
        f1 = int(input("Filas de A: "))
        c1 = int(input("Columnas de A: "))
        f2 = int(input("Filas de B: "))
        c2 = int(input("Columnas de B: "))
        
        if c1 != f2:
            print("Error: No se pueden multiplicar")
            self.resultado = []
            return

        self.matriz_A = [[random.randint(1, 9) for _ in range(c1)] for _ in range(f1)]
        self.matriz_B = [[random.randint(1, 9) for _ in range(c2)] for _ in range(f2)]

        self.resultado = [[0]*c2 for _ in range(f1)]
        for i in range(f1):
            for j in range(c2):
                for k in range(c1):
                    self.resultado[i][j] += self.matriz_A[i][k] * self.matriz_B[k][j]

    def inversa_nxn(self):
        print("\n--- Dimensiones para Matriz Inversa ---")
        n = int(input("Tamaño de la matriz cuadrada: "))
        
        self.matriz_A = [[float(random.randint(1, 9)) for _ in range(n)] for _ in range(n)]

        M = []
        for i in range(n):
            fila = self.matriz_A[i][:]
            for j in range(n):
                fila.append(1.0 if i == j else 0.0)
            M.append(fila)

        for i in range(n):
            if M[i][i] == 0:
                print("Error:intenta de nuevo.")
                self.resultado = []
                return
            pivote = M[i][i]
            for j in range(2*n):
                M[i][j] /= pivote
            for k in range(n):
                if k != i:
                    factor = M[k][i]
                    for j in range(2*n):
                        M[k][j] -= factor * M[i][j]

        self.resultado = []
        for i in range(n):
            self.resultado.append(M[i][n:])

    def matriz_por_vector(self):
        print("\n--- Dimensiones para Matriz por Vector ---")
        filas = int(input("Filas de la matriz: "))
        columnas = int(input("Columnas de la matriz: "))
        
        self.matriz_A = [[random.randint(1, 9) for _ in range(columnas)] for _ in range(filas)]
        self.vector = [random.randint(1, 9) for _ in range(columnas)]

        self.resultado = [0]*filas
        for i in range(filas):
            for j in range(columnas):
                self.resultado[i] += self.matriz_A[i][j] * self.vector[j]
