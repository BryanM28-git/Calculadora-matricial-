# Proyecto Lab 2 - Programacion 3

Hola, aca dejo el readme para el laboratorio de Estructuras de datos y algoritmos de ordenamiento de mecatronica. Lo estuve probando en visual studio code y funciona bien. Basicamente el programa esta dividido en dos clases principales para cumplir con lo de programacion orientada a objetos que pide la guia y se ejecuta todo desde un menu iterativo para que la consola no se cierre de una.

## Explicacion del codigo

### Clase OperacionesMatrices
Primero hize la clase OperacionesMatrices. Aca meti todas las funciones que tienen que ver con los arreglos multidimensionales (listas de listas). Como la guia decia que no se podia usar numpy, toco programar los calculos a mano.
- leer_matriz: pide las filas y columnas y va llenando la matriz con un for.
- suma y producto de matrices: hace las operaciones recorriendo las posiciones. En el producto le puse un if para validar que las dimensiones sirvan para multiplicarse.
- inversa_2x2: saca la determinante y si no es cero, arma la matriz inversa.
- matriz_por_vector: multiplica la matriz bidimensional por un vector.

### Clase Ordenamientos
Despues esta la clase Ordenamientos. Aca puse los metodos para organizar los numeros flotantes que se generan al azar.
- generar_lista: usa la libreria random para crear la lista del tamaño que uno pida.
- burbuja, insercion y seleccion: son los algoritmos clasicos. Organizan los numeros iterando y comparando las posiciones una por una.
- mergesort: este es el que divide el arreglo por mitades de forma recursiva y luego las une ya ordenadas.
- sort_python: llama al metodo .sort() que ya trae python por defecto para comparar.

## Funcionamiento del main
Abajo de todo instancie los objetos matrices y orden de cada clase. Hize un ciclo while True para armar el menu principal y los sub menus. Asi el programa te deja hacer varias operaciones seguidas sin tener que volver a correr el script a cada rato, y solo se sale del todo cuando uno elije la opcion 0.
