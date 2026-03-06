# Clase A: Introducción a los Algoritmos

## ¿Qué es un Algoritmo?

Un **algoritmo** es un conjunto de instrucciones ordenadas y finitas que, cuando se ejecutan, resuelven un problema específico.

**Definición técnica:** Un procedimiento paso a paso, sin ambigüedad, que llega a un resultado en un tiempo finito.

**Definición práctica:** La receta para hacer algo.

---

## Ejemplos Cotidianos de Algoritmos

### Algoritmo 1: Hacer una Taza de Café

```
INICIO
  1. Poner agua en la cafetera
  2. Encender la cafetera
  3. MIENTRAS el café no esté listo, esperar
  4. Verter el café en una taza
  5. Añadir azúcar (opcional)
  6. Revolver
FIN
```

### Algoritmo 2: Seguir una Receta de Cocina

```
INICIO
  1. Reunir los ingredientes
  2. Precalentar el horno a 180°C
  3. Mezclar harina y azúcar
  4. Añadir huevos
  5. Revolver bien
  6. Verter en molde
  7. REPETIR cada 5 minutos: revisar si está cocido
  8. Sacar del horno
FIN
```

### Algoritmo 3: Cruzar la Calle Seguramente

```
INICIO
  1. Llegar al semáforo
  2. MIENTRAS el semáforo esté en rojo, ESPERAR
  3. Mirar a izquierda
  4. Mirar a derecha
  5. SI no vienen carros, cruzar
  6. SI vienen carros, VOLVER AL PASO 3
  7. Llegar al otro lado
FIN
```

---

## Diferencia: Algoritmo vs Programa

| Aspecto | Algoritmo | Programa |
|---------|-----------|----------|
| Lenguaje | Pseudocódigo, Natural | Lenguaje de programación |
| Ejecución | Manual o mental | En computadora |
| Detalle | General | Específico |
| Ejemplo | "Saca la raíz cuadrada" | `import math; result = math.sqrt(x)` |

**Analogía:** El algoritmo es el plano, el programa es la casa construida.

---

## Características de un Buen Algoritmo

### 1. **Finitud**
Debe terminar en un número finito de pasos.

❌ Malo:
```
REPETIR INFINITAMENTE:
  Sumar 1 a X
```

✓ Bueno:
```
REPETIR MIENTRAS X < 100:
  Sumar 1 a X
```

### 2. **Precisión**
Cada instrucción debe ser clara y unívoca.

❌ Malo:
```
Corta el pollo en pedazos
```

✓ Bueno:
```
Corta el pollo en cubos de 2 cm x 2 cm
```

### 3. **Efectividad**
Las operaciones deben ser simples y realizables.

❌ Malo:
```
Encuentra la raíz cúbica de 1729 mentalmente
```

✓ Bueno:
```
Usa una calculadora para encontrar la raíz cúbica de 1729
```

### 4. **Entrada (Input)**
Generalmente necesita datos iniciales.

Ejemplo: El algoritmo de "mayor de 3 números" necesita esos 3 números como entrada.

### 5. **Salida (Output)**
Produce un resultado.

Ejemplo: El número mayor.

---

## Algoritmos en la Vida Diaria

Sin darte cuenta, usas algoritmos constantemente:

- **Ir al trabajo:** Algoritmo de navegación
- **Buscar algo en Google:** Algoritmo de búsqueda
- **Pedir comida en app:** Algoritmo de recomendación
- **Netflix sugiere películas:** Algoritmo de predicción
- **Juego de ajedrez IA:** Algoritmo de decisión

---

## Niveles de Abstracción

### Nivel 1: Descripción Natural

```
Encuentra el número más grande entre tres números
```

### Nivel 2: Pseudocódigo

```
INICIO
  Leer numero1, numero2, numero3
  mayor = numero1
  SI numero2 > mayor ENTONCES
    mayor = numero2
  FIN SI
  SI numero3 > mayor ENTONCES
    mayor = numero3
  FIN SI
  Mostrar mayor
FIN
```

### Nivel 3: Diagrama de Flujo

```
  [Inicio]
     ↓
[Lee n1, n2, n3]
     ↓
[mayor = n1]
     ↓
  n2 > mayor?
   /       \
  SÍ        NO
  ↓         ↓
[mayor=n2] [continúa]
  ↓         ↓
  ----------
     ↓
  n3 > mayor?
   /       \
  SÍ        NO
  ↓         ↓
[mayor=n3] [continúa]
  ↓         ↓
  ----------
     ↓
 [Muestra mayor]
     ↓
  [Fin]
```

### Nivel 4: Código Python

```python
numero1 = int(input("Primer número: "))
numero2 = int(input("Segundo número: "))
numero3 = int(input("Tercer número: "))

mayor = numero1
if numero2 > mayor:
    mayor = numero2
if numero3 > mayor:
    mayor = numero3

print(f"El mayor es: {mayor}")
```

---

## El Proceso Completo: Del Problema al Código

1. **Entender el problema** - ¿Qué necesito resolver?
2. **Pensar en el algoritmo** - ¿Cuáles son los pasos?
3. **Escribir pseudocódigo** - Descripción clara
4. **Hacer diagrama de flujo** - Visualización
5. **Codificar** - Traducir a Python
6. **Probar** - ¿Funciona?
7. **Depurar** - Si hay errores, arreglar

---

## Puntos Clave para Recordar

1. **Algoritmo ≠ Programa** - Algoritmo es el "qué", programa es el "cómo"
2. **Toda programación comienza con un algoritmo** - No codifiques sin pensar primero
3. **Los algoritmos resuelven problemas específicos** - No son mágicos, son pasos lógicos
4. **Puedes describir algoritmos sin código** - En pseudocódigo o lenguaje natural

---

## Para la Próxima Clase B

Aprenderemos:
- Herramientas formales: Pseudocódigo y Diagramas de Flujo
- El proceso de programación paso a paso
- Ejemplos prácticos en Python

