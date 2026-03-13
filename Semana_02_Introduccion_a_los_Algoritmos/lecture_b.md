# Flowcharts y Pseudocódigo: Visualizar Algoritmos

## Objetivo

Aprender a **dibujar y escribir algoritmos** antes de codificar, para que cualquiera (ingeniero o no) entienda tu lógica.

---

## ¿Qué es Pseudocódigo?

**Pseudocódigo** = código que parece lenguaje humano, no Python.

**Ventaja:** Lo entiende cualquiera, sin necesidad de saber programar.

### Ejemplo: Control de Calidad del Concreto

**Pseudocódigo:**

```
ALGORITMO: Verificar Concreto

INICIO
  LEER f_c_medido
  
  SI f_c_medido >= 210 ENTONCES
    IMPRIMIR "APROBADO"
  SINO
    IMPRIMIR "RECHAZADO"
  FIN SI
FIN
```

**Python:**

```python
f_c_medido = float(input("f'c medido: "))

if f_c_medido >= 210:
    print("APROBADO")
else:
    print("RECHAZADO")
```

**Diferencia:** El pseudocódigo usa palabras como "SI" y "ENTONCES" en lugar de `if` y `:`.

---

## Elementos del Pseudocódigo

| Elemento | Pseudocódigo | Python |
|---|---|---|
| Asignar | `x = 10` | `x = 10` |
| Entrada | `LEER x` | `x = input()` |
| Salida | `IMPRIMIR x` | `print(x)` |
| Decisión | `SI condición ENTONCES...` | `if condición:` |
| Ciclo | `MIENTRAS condición HACER...` | `while condición:` |
| Fin | `FIN` | (fin de bloque) |

---

## ¿Qué es un Flowchart (Diagrama de Flujo)?

Un **flowchart** es un **dibujo** de tu algoritmo usando símbolos estándar:

### Símbolos Básicos

```
┌─────────────┐
│   INICIO    │  (Óvalo) = Comenzar o terminar
└─────────────┘

┌─────────────┐
│ x = 10      │  (Rectángulo) = Asignación/Proceso
└─────────────┘

┌─────────────┐
│  ¿x >= 210? │  (Rombo) = Decisión (SÍ/NO)
└─────────────┘

  ↓            (Flecha) = Dirección del flujo

¯¯¯¯¯¯¯¯¯¯¯
  Entrada    (Paralelogramo) = Entrada/Salida
¯¯¯¯¯¯¯¯¯¯¯
```

---

## Ejemplo: Control de Calidad del Concreto

### Pseudocódigo

```
ALGORITMO: Verificador de Concreto

INICIO
  LEER f_c_medido
  DEFINIR f_c_minimo = 210
  
  SI f_c_medido >= f_c_minimo ENTONCES
    IMPRIMIR "MUESTRA APROBADA"
  SINO
    IMPRIMIR "MUESTRA RECHAZADA"
  FIN SI
  
FIN
```

### Flowchart (ASCII)

```
        ┌──────────┐
        │  INICIO  │
        └────┬─────┘
             │
             ▼
        ┌──────────────┐
        │ LEER f_c     │
        └────┬─────────┘
             │
             ▼
        ┌──────────────┐
        │  ¿f_c>=210?  │
        └────┬─────────┘
             │
         SÍ │ NO
           │   │
           ▼   ▼
    ┌──────────┐ ┌──────────────┐
    │APROBADO  │ │ RECHAZADO    │
    └────┬─────┘ └──────┬───────┘
         │              │
         └──────┬───────┘
                ▼
           ┌─────────┐
           │   FIN   │
           └─────────┘
```

### Código Python

```python
f_c_medido = float(input("Ingresa f'c medido (kg/cm²): "))
f_c_minimo = 210

if f_c_medido >= f_c_minimo:
    print("MUESTRA APROBADA")
else:
    print("MUESTRA RECHAZADA")
```

---

## Ejemplo Más Complejo: Diseño de Mezcla Simplificado

### Pseudocódigo

```
ALGORITMO: Determinar Relación Agua-Cemento

INICIO
  LEER f_c_deseado
  
  SI f_c_deseado <= 175 ENTONCES
    w_c = 0.60
  SINO SI f_c_deseado <= 210 ENTONCES
    w_c = 0.57
  SINO SI f_c_deseado <= 280 ENTONCES
    w_c = 0.50
  SINO
    w_c = 0.45
  FIN SI
  
  IMPRIMIR "Para f'c = " + f_c + ", w/c = " + w_c
  
FIN
```

### Código Python

```python
f_c = float(input("f'c deseado (kg/cm²): "))

if f_c <= 175:
    w_c = 0.60
elif f_c <= 210:
    w_c = 0.57
elif f_c <= 280:
    w_c = 0.50
else:
    w_c = 0.45

print(f"Para f'c = {f_c}, w/c = {w_c}")
```

---

## Ejemplo de Ciclo: Acumulador de Costos

### Pseudocódigo

```
ALGORITMO: Sumar costos de materiales

INICIO
  total = 0
  contador = 0
  
  MIENTRAS verdadero HACER
    LEER precio
    
    SI precio == 0 ENTONCES
      ROMPER  (salir del ciclo)
    FIN SI
    
    total = total + precio
    contador = contador + 1
  FIN MIENTRAS
  
  SI contador > 0 ENTONCES
    promedio = total / contador
    IMPRIMIR "Total: " + total
    IMPRIMIR "Promedio: " + promedio
  FIN SI
  
FIN
```

### Código Python

```python
total = 0
contador = 0

while True:
    precio = float(input("Precio de material (0 para terminar): "))
    
    if precio == 0:
        break
    
    total = total + precio
    contador = contador + 1

if contador > 0:
    promedio = total / contador
    print(f"Total: Q {total:,.2f}")
    print(f"Promedio: Q {promedio:,.2f}")
```

---

## Herramientas para Dibujar Flowcharts

1. **Draw.io** (en línea, gratis) → www.draw.io
2. **Lucidchart** (en línea, con versión gratis)
3. **Microsoft Visio** (pago)
4. **Mermaid** (código, se convierte a diagrama)
5. **Papel y lápiz** (para clase)

### Ejemplo con Mermaid

```mermaid
flowchart TD
    A[INICIO] --> B[Leer f_c]
    B --> C{f_c >= 210?}
    C -->|SÍ| D[APROBADO]
    C -->|NO| E[RECHAZADO]
    D --> F[FIN]
    E --> F
```

---

## Pasos para Diseñar un Algoritmo

### 1. **Define el Problema**
¿Qué necesitas calcular o decidir?

**Ejemplo:** Calcular si el concreto cumple norma

### 2. **Identifica Datos de Entrada**
¿Qué información necesitas del usuario?

**Ejemplo:** f'c medido, f'c mínimo

### 3. **Define Procesos/Decisiones**
¿Qué cálculos o comparaciones harás?

**Ejemplo:** Comparar f'c medido >= 210

### 4. **Define Datos de Salida**
¿Qué mostrarás al usuario?

**Ejemplo:** "APROBADO" o "RECHAZADO"

### 5. **Escribe Pseudocódigo**
Describe los pasos en lenguaje casi natural

### 6. **Dibuja Flowchart**
Visualiza el flujo con símbolos

### 7. **Código Python**
Traduce el pseudocódigo a Python

---

## Ventajas de Pseudocódigo + Flowchart

| Ventaja | Por Qué |
|---|---|
| **Claridad** | Ves la lógica sin sintaxis Python |
| **Comunicación** | Otros ingenieros lo entienden |
| **Reutilización** | Mismo flowchart para distintos lenguajes |
| **Detección de Errores** | Errores lógicos antes de codificar |
| **Documentación** | Tu código quedará documentado |

---

## Resumen

- ✓ **Pseudocódigo** = algoritmo en lenguaje casi natural
- ✓ **Flowchart** = diagrama visual del algoritmo
- ✓ Ambos ayudan a **clarificar tu lógica** antes de codificar
- ✓ Útil para **comunicar** con otros ingenieros
- ✓ Próxima semana: variables y tipos de datos (preparación para decisiones complejas)

---

## Ejercicio

Escribe **pseudocódigo y flowchart** para:
**"Clasificar un suelo según su índice de plasticidad"**

Datos:
- IP (Índice de Plasticidad)
- Si IP < 15 → Arena
- Si 15 <= IP < 30 → Limo
- Si IP >= 30 → Arcilla

