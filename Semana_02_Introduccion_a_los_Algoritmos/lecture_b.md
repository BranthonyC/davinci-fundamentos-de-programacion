# Clase B: Herramientas de Descripción de Algoritmos - Pseudocódigo y Diagramas de Flujo

## Parte 1: Pseudocódigo

### ¿Qué es Pseudocódigo?

Pseudocódigo es una forma de escribir algoritmos usando una mezcla de lenguaje natural y estructura similar a código de programación. No es código ejecutable, pero es claro y preciso.

**Ventaja:** Es independiente del lenguaje de programación. Puedes escribirlo en pseudocódigo y luego convertirlo a Python, Java, C++, etc.

---

## Sintaxis Básica de Pseudocódigo

### Estructura General

```
ALGORITMO nombre_del_algoritmo
  ENTRADA: descripción de datos de entrada
  SALIDA: descripción de datos de salida
  
  INICIO
    instrucción 1
    instrucción 2
    ...
  FIN
```

### Asignación

```
variable = valor
x = 10
nombre = "Juan"
suma = a + b
```

### Entrada/Salida

```
LEER variable       (obtener entrada del usuario)
ESCRIBIR variable  (mostrar salida)

Ejemplo:
  LEER edad
  ESCRIBIR "Tu edad es: ", edad
```

### Condicional

```
SI condición ENTONCES
  instrucciones si es verdadero
FIN SI

SI condición ENTONCES
  instrucciones si es verdadero
SINO
  instrucciones si es falso
FIN SI

SI condición1 ENTONCES
  instrucciones
SINO SI condición2 ENTONCES
  instrucciones
SINO
  instrucciones
FIN SI
```

### Ciclos

#### MIENTRAS (While Loop)

```
MIENTRAS condición HACER
  instrucciones que se repiten
FIN MIENTRAS
```

#### REPETIR HASTA (Do-While)

```
REPETIR
  instrucciones
HASTA condición
```

#### PARA (For Loop)

```
PARA i = 1 HASTA 10 HACER
  instrucciones
FIN PARA
```

### Operadores

- Aritméticos: `+`, `-`, `*`, `/`, `MOD`, `^` (potencia)
- Comparación: `=`, `!=`, `<`, `>`, `<=`, `>=`
- Lógicos: `Y` (AND), `O` (OR), `NO` (NOT)

---

## Ejemplo Completo: Encontrar el Mayor de 3 Números

### Pseudocódigo

```
ALGORITMO EncontrarMayor
  ENTRADA: tres números (a, b, c)
  SALIDA: el número más grande
  
  INICIO
    LEER a, b, c
    
    mayor = a
    
    SI b > mayor ENTONCES
      mayor = b
    FIN SI
    
    SI c > mayor ENTONCES
      mayor = c
    FIN SI
    
    ESCRIBIR "El mayor es: ", mayor
  FIN
```

### Código Python Equivalente

```python
# Leer entrada
a = int(input("Primer número: "))
b = int(input("Segundo número: "))
c = int(input("Tercer número: "))

# Encontrar mayor
mayor = a
if b > mayor:
    mayor = b
if c > mayor:
    mayor = c

# Mostrar resultado
print(f"El mayor es: {mayor}")
```

**Fíjate:** El pseudocódigo es casi idéntico al Python, solo con estructura diferente.

---

## Parte 2: Diagramas de Flujo

### ¿Qué es un Diagrama de Flujo?

Un diagrama de flujo es una representación visual de un algoritmo usando símbolos y flechas. Muestra el flujo de ejecución.

### Símbolos Principales

```
┌──────────┐      ÓVALO: Inicio/Fin
│  Inicio  │
└────┬─────┘

     │
     ↓

┌──────────────────┐   RECTÁNGULO: Proceso/Asignación
│   x = 10         │
└────┬─────────────┘

     │
     ↓

   ◇ ◇ ◇           ROMBO: Decisión (condición)
  / ◇ ◇ \
 /  SI?  \
◇ ◇ ◇ ◇ ◇ ◇ ◇
     │
  SÍ│  │NO
     ↓  ↓

┌──────────────┐   PARALELOGRAMO: Entrada/Salida
│  LEER valor  │
└──────────────┘

     │
     ↓

┌──────────────────┐   RECTÁNGULO REDONDEADO: Fin
│      Fin         │
└──────────────────┘
```

---

## Ejemplo: Diagrama de Flujo del Mayor de 3 Números

```
     ┌─────────┐
     │ Inicio  │
     └────┬────┘
          │
          ↓
    ┌──────────────────┐
    │ LEER a, b, c     │
    └────┬─────────────┘
         │
         ↓
    ┌──────────────────┐
    │ mayor = a        │
    └────┬─────────────┘
         │
         ↓
        ◇ b > mayor?
       / \
      /   \
    SÍ     NO
    /       \
   ↓         ↓
  mayor=b   continúa
   |        |
   └────┬───┘
        │
        ↓
       ◇ c > mayor?
      / \
     /   \
   SÍ     NO
   /       \
  ↓         ↓
 mayor=c  continúa
  |        |
  └────┬───┘
       │
       ↓
  ┌──────────────────────┐
  │ ESCRIBIR mayor       │
  └────┬─────────────────┘
       │
       ↓
    ┌──────┐
    │ Fin  │
    └──────┘
```

---

## Parte 3: El Proceso Completo de Programación

### Paso 1: Entender el Problema

**Problema:** "Encuentra el mayor de tres números"

**Análisis:**
- Entrada: tres números
- Proceso: comparar
- Salida: el número mayor

### Paso 2: Diseñar el Algoritmo

```
ALGORITMO EncontrarMayor
  ENTRADA: a, b, c (tres números)
  SALIDA: el número más grande
  
  INICIO
    LEER a, b, c
    mayor = a
    SI b > mayor ENTONCES mayor = b
    SI c > mayor ENTONCES mayor = c
    ESCRIBIR mayor
  FIN
```

### Paso 3: Visualizar con Diagrama de Flujo

(Como el ejemplo anterior)

### Paso 4: Codificar en Python

```python
a = int(input("Primer número: "))
b = int(input("Segundo número: "))
c = int(input("Tercer número: "))

mayor = a
if b > mayor:
    mayor = b
if c > mayor:
    mayor = c

print(f"El mayor es: {mayor}")
```

### Paso 5: Pruebas

```
Test 1: a=5, b=3, c=7  → Resultado: 7 ✓
Test 2: a=10, b=10, c=9 → Resultado: 10 ✓
Test 3: a=1, b=2, c=3  → Resultado: 3 ✓
Test 4: a=-5, b=-1, c=-3 → Resultado: -1 ✓
```

---

## Otro Ejemplo: Cambio de Moneda

### Problema
Dado el costo de un artículo y el monto pagado, calcula el cambio.

### Pseudocódigo

```
ALGORITMO CalcularCambio
  ENTRADA: costo, monto_pagado
  SALIDA: cambio
  
  INICIO
    LEER costo, monto_pagado
    
    SI monto_pagado < costo ENTONCES
      ESCRIBIR "Pago insuficiente"
    SINO
      cambio = monto_pagado - costo
      ESCRIBIR "El cambio es: ", cambio
    FIN SI
  FIN
```

### Código Python

```python
costo = float(input("Costo del artículo: $"))
monto_pagado = float(input("Monto pagado: $"))

if monto_pagado < costo:
    print("Pago insuficiente")
else:
    cambio = monto_pagado - costo
    print(f"El cambio es: ${cambio:.2f}")
```

---

## Resumen: Flujo del Proceso

```
Problema Real
     ↓
Análisis del Problema
     ↓
Diseño del Algoritmo (Pseudocódigo)
     ↓
Visualización (Diagrama de Flujo)
     ↓
Implementación (Código Python)
     ↓
Pruebas y Depuración
     ↓
Programa Funcional
```

---

## Puntos Clave

1. **Pseudocódigo es tu amigo** - Escríbelo ANTES de codificar
2. **Diagramas de flujo visualizan la lógica** - Ayuda a encontrar errores
3. **El proceso es iterativo** - Prueba, depura, mejora
4. **Pruebas son esenciales** - Valida con casos diferentes
5. **Documentación es importante** - Comenta tu código

---

## Próxima Semana

**Semana 3: Variables, Tipos de Datos y Expresiones**
- Qué es una variable
- Tipos de datos en Python
- Operadores aritméticos

