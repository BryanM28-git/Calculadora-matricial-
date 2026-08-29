from GUIA2 import OperacionesMatrices
from Guia2_operaciones import Ordenamientos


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
                print("3. Inversa 2x2")
                print("4. Matriz por vector")
                print("0. Volver")

                op = input("Seleccione: ")

                if op == "1":
                    matrices.suma_matrices()
                elif op == "2":
                    matrices.producto_matrices()
                elif op == "3":
                    matrices.inversa_2x2()
                elif op == "4":
                    matrices.matriz_por_vector()
                elif op == "0":
                    break
                else:
                    print("Opción inválida")

        elif opcion == "2":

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
                elif op == "2":
                    orden.insercion()
                elif op == "3":
                    orden.seleccion()
                elif op == "4":
                    orden.mergesort()
                elif op == "5":
                    orden.sort_python()
                elif op == "0":
                    break
                else:
                    print("Opción inválida")

        elif opcion == "0":
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida")