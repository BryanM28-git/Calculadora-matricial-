from GUIA2 import OperacionesMatrices
from Guia2_operaciones import Ordenamientos

def imprimir_matriz(matriz):
    if not matriz:
        return
        
    for fila in matriz:
        for val in fila:
            print(round(val, 2), end="\t")
            
        print()

if __name__ == "__main__":
    
    matrices = OperacionesMatrices()
    orden = Ordenamientos()

    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1. Operaciones con matrices")
        print("2. Ordenamiento de listas")
        print("0. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            while True:
                print("\n--- SUBMENU MATRICES ---")
                print("1. Suma de matrices")
                print("2. Producto de matrices")
                print("3. Inversa de matriz NxN")
                print("4. Matriz por vector")
                print("0. Volver")

                op = input("Seleccione: ")

                if op == "1":
                    matrices.suma_matrices()
                    print("\nMatriz A generada:")
                    imprimir_matriz(matrices.get_matriz_A())
                    print("\nMatriz B generada:")
                    imprimir_matriz(matrices.get_matriz_B())
                    print("\n--- Resultado de la Suma ---")
                    imprimir_matriz(matrices.get_resultado())
                    
                elif op == "2":
                    matrices.producto_matrices()
                    if matrices.get_resultado():
                        print("\nMatriz A generada:")
                        imprimir_matriz(matrices.get_matriz_A())
                        print("\nMatriz B generada:")
                        imprimir_matriz(matrices.get_matriz_B())
                        print("\n--- Resultado del Producto ---")
                        imprimir_matriz(matrices.get_resultado())
                        
                elif op == "3":
                    matrices.inversa_nxn()
                    if matrices.get_resultado():
                        print("\nMatriz Original generada:")
                        imprimir_matriz(matrices.get_matriz_A())
                        print("\n--- Resultado de la Inversa ---")
                        imprimir_matriz(matrices.get_resultado())
                        
                elif op == "4":
                    matrices.matriz_por_vector()
                    print("\nMatriz generada:")
                    imprimir_matriz(matrices.get_matriz_A())
                    print(f"\nVector generado: {matrices.get_vector()}")
                    print("\n--- Resultado (Matriz * Vector) ---")
                    print(matrices.get_resultado())
                    
                elif op == "0":
                    break
                else:
                    print("Opción inválida")

        elif opcion == "2":
            n = int(input("\nIngrese la cantidad de números aleatorios para la lista: "))
            orden.n = n
            orden.generar_lista()
            print("Lista generada:", orden.get_lista_original())

            while True:
                print("\n--- SUBMENU ORDENAMIENTOS ---")
                print("1. Burbuja")
                print("2. Inserción")
                print("3. Selección")
                print("4. MergeSort")
                print("5. sort() de Python")
                print("0. Volver")

                op = input("Seleccione: ")

                if op == "1":
                    orden.burbuja()
                    print("\nLista ordenada (Burbuja):", orden.get_resultado())
                elif op == "2":
                    orden.insercion()
                    print("\nLista ordenada (Inserción):", orden.get_resultado())
                elif op == "3":
                    orden.seleccion()
                    print("\nLista ordenada (Selección):", orden.get_resultado())
                elif op == "4":
                    orden.mergesort()
                    print("\nLista ordenada (MergeSort):", orden.get_resultado())
                elif op == "5":
                    orden.sort_python()
                    print("\nLista ordenada (sort de Python):", orden.get_resultado())
                elif op == "0":
                    break
                else:
                    print("Opción inválida")

        elif opcion == "0":
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida")
