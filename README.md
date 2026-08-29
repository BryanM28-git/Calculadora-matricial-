# Laboratorio 2: Estructuras de datos y Algoritmos de ordenamiento

## Descripción
Este proyecto contiene la solución a la Práctica de Laboratorio 2 de la asignatura Programación 3. El objetivo principal de esta práctica es diferenciar e implementar distintos métodos de ordenamiento y aplicar los conceptos de la programación orientada a objetos utilizando listas y matrices dinámicas en Python.

## Diagrama de Clases (UML)
El diseño del programa sigue el paradigma de Programación Orientada a Objetos (POO), separando las responsabilidades lógicas en dos clases principales que son instanciadas desde el bloque principal (`__main__`) para interactuar a través de un menú iterativo.

```mermaid
classDiagram
    class OperacionesMatrices {
        +leer_matriz(filas: int, columnas: int) list
        +suma_matrices() void
        +producto_matrices() void
        +inversa_2x2() void
        +matriz_por_vector() void
    }
    class Ordenamientos {
        +generar_lista() list
        +burbuja() void
        +insercion() void
        +seleccion() void
        +merge(A: list) void
        +mergesort() void
        +sort_python() void
    }
    OperacionesMatrices ..> __main__ : Instanciado en el menú
    Ordenamientos ..> __main__ : Instanciado en el menú
