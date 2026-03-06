# Diapositivas: Pseudocódigo, Diagramas de Flujo y Proceso de Programación

## Diapositiva 1: Título
**Herramientas de Algoritmos: Pseudocódigo y Diagramas de Flujo**
- Universidad Da Vinci de Guatemala
- Fundamentos de Programación 1
- Semana 2, Clase B

---

## Diapositiva 2: Pseudocódigo
```
Mezcla de lenguaje natural + estructura de código
No es ejecutable
Independiente del lenguaje de programación
Puente entre algoritmo y código
```

---

## Diapositiva 3: Sintaxis de Pseudocódigo
```
ALGORITMO nombre
  ENTRADA: variables de entrada
  SALIDA: variables de salida
  
  INICIO
    instrucción 1
    instrucción 2
    ...
  FIN
```

---

## Diapositiva 4: Estructuras de Control en Pseudocódigo
```
SI condición ENTONCES
  acciones
FIN SI

MIENTRAS condición HACER
  acciones
FIN MIENTRAS

PARA i = 1 HASTA n HACER
  acciones
FIN PARA
```

---

## Diapositiva 5: Ejemplo - Mayor de 3 Números (Pseudocódigo)
```
ALGORITMO EncontrarMayor
  LEER a, b, c
  mayor = a
  SI b > mayor ENTONCES mayor = b
  SI c > mayor ENTONCES mayor = c
  ESCRIBIR mayor
FIN
```

---

## Diapositiva 6: Símbolos de Diagrama de Flujo
```
[Óvalo]        = Inicio/Fin
[Rectángulo]   = Proceso
[Rombo]        = Decisión
[Paralelogramo]= Entrada/Salida
[Flechas]      = Flujo
```

---

## Diapositiva 7: Diagrama de Flujo - Mayor
```
    [Inicio]
       ↓
   [LEER a,b,c]
       ↓
    [mayor=a]
       ↓
    ◇ b>mayor?
   / \
  SÍ  NO
  ↓   ↓
 [mayor=b]
   ↓
   ... (similarmente con c)
   ↓
 [ESCRIBIR mayor]
   ↓
  [Fin]
```

---

## Diapositiva 8: Proceso Completo
```
1. Entender Problema
   ↓
2. Diseñar Algoritmo (Pseudocódigo)
   ↓
3. Crear Diagrama de Flujo
   ↓
4. Codificar (Python)
   ↓
5. Probar
   ↓
6. Programa Funcional
```

---

## Diapositiva 9: Python vs Pseudocódigo
```
Pseudocódigo              Python
───────────────           ──────────
LEER a                    a = int(input("a: "))
SI a > b ENTONCES         if a > b:
ESCRIBIR a                    print(a)
```

---

## Diapositiva 10: Próxima Semana
**Variables, Tipos de Datos y Expresiones**
- ¿Qué es una variable?
- int, float, str, bool
- Operadores aritméticos

