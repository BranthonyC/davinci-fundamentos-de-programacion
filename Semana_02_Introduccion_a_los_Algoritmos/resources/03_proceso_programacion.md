# Recurso: El Proceso de Programación

## Las 6 Fases de Desarrollo

### 1. Análisis del Problema

Antes de escribir una sola línea, entiende completamente qué necesitas resolver.

**Preguntas clave:**
- ¿Cuál es exactamente el problema?
- ¿Qué datos tengo como entrada?
- ¿Qué resultado necesito?
- ¿Hay restricciones o casos especiales?

**Ejemplo:** Problema de Cambio
- Entrada: costo del producto, monto pagado
- Salida: el cambio
- Restricción: el monto pagado debe ser >= costo

### 2. Diseño del Algoritmo

Crea el plan sin preocuparte por la sintaxis de un lenguaje específico.

**Herramientas:**
- Pseudocódigo
- Diagramas de flujo
- Listas numeradas
- Tablas

**Ventaja:** Si cometes errores aquí, son fáciles de arreglar.

### 3. Implementación

Traduce tu algoritmo a código en un lenguaje de programación.

**En este curso:** Python

**Proceso:**
- Escribir el código
- Seguir las reglas de sintaxis
- Mantener código limpio y comentado

### 4. Pruebas

Ejecuta tu programa con diferentes entradas para verificar que funciona.

**Tipos de Pruebas:**
- **Casos normales:** datos típicos
- **Casos límite:** valores extremos
- **Casos de error:** entradas inválidas

**Ejemplo de pruebas para "Mayor de 3 números":**
```
Test 1: 5, 3, 7 → 7 (todos diferentes)
Test 2: 10, 10, 9 → 10 (dos iguales)
Test 3: 1, 1, 1 → 1 (todos iguales)
Test 4: -5, -10, -1 → -1 (negativos)
Test 5: 0, -5, 5 → 5 (incluye cero)
```

### 5. Depuración

Si las pruebas revelan errores, encuentra y corrígelos.

**Técnicas:**
- Lee el código línea por línea
- Usa `print()` para ver valores intermedios
- Verifica lógica condicional
- Revisa límites de ciclos

### 6. Mantenimiento y Documentación

Documenta tu código para que otros (o tú después) lo entiendan.

**Documentación incluye:**
- Comentarios en el código
- Descripción del propósito
- Explicación de partes complejas
- Ejemplos de uso

## Ciclo Iterativo

El proceso no es lineal. Frecuentemente necesitas volver atrás:

```
Análisis
  ↓
Diseño ← (Si hay problema, vuelve acá)
  ↓
Implementación ← (Si hay error, vuelve acá)
  ↓
Pruebas
  ↓
¿Funciona?
  ├─ SI → Documentar y completar
  └─ NO → Vuelve a Depuración
```

## Ejemplo Completo: Calculadora de Cambio

### Fase 1: Análisis

**Problema:** Una tienda necesita una aplicación que calcule el cambio cuando un cliente paga.

**Entrada:**
- Costo del artículo (número decimal)
- Monto pagado (número decimal)

**Salida:**
- Cantidad de cambio a dar

**Casos especiales:**
- Si paga menos, indicar error
- Si es exacto, cambio es 0
- Mostrar con 2 decimales

### Fase 2: Diseño (Pseudocódigo)

```
ALGORITMO CalcularCambio
  ENTRADA: costo, monto_pagado
  SALIDA: cambio
  
  INICIO
    LEER costo, monto_pagado
    
    SI monto_pagado < costo ENTONCES
      ESCRIBIR "Pago insuficiente"
      RETORNAR
    FIN SI
    
    cambio = monto_pagado - costo
    
    ESCRIBIR "Cambio: $", cambio
  FIN
```

### Fase 3: Implementación (Python)

```python
# Calculadora de Cambio
costo = float(input("Ingrese el costo del artículo: $"))
monto_pagado = float(input("Ingrese el monto pagado: $"))

if monto_pagado < costo:
    print("Error: Pago insuficiente")
else:
    cambio = monto_pagado - costo
    print(f"Su cambio es: ${cambio:.2f}")
```

### Fase 4: Pruebas

```
Test 1: costo=10, pagado=20 → cambio=10.00 ✓
Test 2: costo=10, pagado=10 → cambio=0.00 ✓
Test 3: costo=10, pagado=5 → Error ✓
Test 4: costo=9.99, pagado=10 → cambio=0.01 ✓
Test 5: costo=0.50, pagado=100 → cambio=99.50 ✓
```

### Fase 5: Depuración

(Si hubiera errores, los corregiríamos aquí)

### Fase 6: Documentación

```python
"""
Calculadora de Cambio

Este programa calcula el cambio que debe dar un vendedor
cuando un cliente compra un artículo y paga en efectivo.

Requisitos:
- El costo debe ser positivo
- El monto pagado debe ser positivo
- Si el pago es insuficiente, se muestra error

Ejemplo:
  Artículo cuesta $10.00
  Cliente paga $20.00
  Cambio: $10.00
"""

costo = float(input("Ingrese el costo del artículo: $"))
monto_pagado = float(input("Ingrese el monto pagado: $"))

# Validar que el pago sea suficiente
if monto_pagado < costo:
    print("Error: Pago insuficiente")
else:
    # Calcular el cambio
    cambio = monto_pagado - costo
    # Mostrar con 2 decimales
    print(f"Su cambio es: ${cambio:.2f}")
```

### Fase 4: Pruebas

```
Test 1: costo=10, pagado=20 → cambio=10.00 ✓
Test 2: costo=10, pagado=10 → cambio=0.00 ✓
Test 3: costo=10, pagado=5 → Error ✓
Test 4: costo=9.99, pagado=10 → cambio=0.01 ✓
Test 5: costo=0.50, pagado=100 → cambio=99.50 ✓
```

## Resumen

La programación no es solo escribir código. Es un proceso completo:
1. Entiende el problema
2. Diseña la solución
3. Implementa el código
4. Prueba exhaustivamente
5. Depura errores
6. Documenta todo

Dominar este proceso es más importante que dominar un lenguaje específico.

