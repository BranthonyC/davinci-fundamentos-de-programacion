# Recurso: Conceptos Fundamentales de Algoritmos

## Definición Formal

Un algoritmo es una secuencia finita de pasos bien definidos que, dado un conjunto de datos de entrada, produce un resultado en un tiempo finito.

## Propiedades de un Algoritmo

1. **Finitud:** Termina después de un número finito de pasos
2. **Definitud:** Cada paso debe estar bien definido sin ambigüedad
3. **Entrada:** Tiene cero o más datos de entrada
4. **Salida:** Produce uno o más resultados
5. **Efectividad:** Las operaciones deben ser realizables en la práctica

## Clasificación de Algoritmos

### Por Estructura
- **Secuencial:** Pasos ejecutados uno tras otro
- **Condicional:** Contiene decisiones (SI/NO)
- **Iterativo:** Contiene repeticiones (REPETIR/MIENTRAS)
- **Recursivo:** Se llama a sí mismo

### Por Complejidad
- **Lineales:** O(n) - tiempo proporcional a tamaño entrada
- **Cuadráticas:** O(n²) - tiempo proporcional al cuadrado
- **Exponenciales:** O(2^n) - muy lentos

## Análisis de Complejidad

La **complejidad temporal** mide cuánto tiempo toma un algoritmo.

Ejemplo: Búsqueda lineal vs búsqueda binaria
- Búsqueda lineal: O(n) - revisa cada elemento
- Búsqueda binaria: O(log n) - divide en mitades

**Para 1 millón de elementos:**
- Lineal: ~1 millón de pasos
- Binaria: ~20 pasos

## Estrategias Comunes

### Divide y Conquista
- Divide el problema en subproblemas más pequeños
- Resuelve cada subproblema
- Combina las soluciones
- Ejemplo: Merge Sort, Quick Sort

### Greedy (Codicioso)
- Toma la mejor opción en cada paso
- No siempre óptimo globalmente
- Muy rápido
- Ejemplo: Problema del cambio

### Programación Dinámica
- Almacena resultados intermedios
- Evita recalcular lo mismo
- Más lento pero más eficiente en memoria
- Ejemplo: Fibonacci optimizado

## Ejemplos de Algoritmos Famosos

### Algoritmo de Euclides (MCD)
```
Encuentra el Máximo Común Divisor de dos números

MIENTRAS b != 0:
  temp = b
  b = a MOD b
  a = temp
RETORNAR a
```

### Búsqueda Binaria
```
Busca un valor en un array ordenado

izquierda = 0
derecha = tamaño - 1
MIENTRAS izquierda <= derecha:
  medio = (izquierda + derecha) / 2
  SI array[medio] = valor ENTONCES
    RETORNAR medio
  SINO SI array[medio] < valor ENTONCES
    izquierda = medio + 1
  SINO
    derecha = medio - 1
RETORNAR -1 (no encontrado)
```

## Big-O Notation (Notación de Complejidad)

| Notación | Nombre | Ejemplo |
|----------|--------|---------|
| O(1) | Constante | Acceder array por índice |
| O(log n) | Logarítmica | Búsqueda binaria |
| O(n) | Lineal | Búsqueda lineal |
| O(n log n) | Lineal-logarítmica | Merge sort |
| O(n²) | Cuadrática | Bubble sort |
| O(n³) | Cúbica | Multiplicación matrices |
| O(2^n) | Exponencial | Fibonacci ingenuo |
| O(n!) | Factorial | Permutaciones |

