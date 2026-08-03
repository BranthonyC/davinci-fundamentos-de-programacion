# Ejercicio — Problemas de Mediana Escala
### Calculadora de Volumen y Costo de Concreto para Zapata

---

## El Problema

Una empresa constructora necesita calcular el **volumen de concreto** y el
**costo estimado** para construir una zapata rectangular (cimiento de concreto).

El ingeniero ingresa las dimensiones de la zapata y el precio del concreto
por metro cúbico, y el sistema debe entregar un reporte completo.

---

## Datos de entrada

| Dato | Unidad | Descripción |
|---|---|---|
| Largo | metros | Dimensión larga de la zapata |
| Ancho | metros | Dimensión corta de la zapata |
| Espesor | metros | Grosor de la zapata |
| Precio del concreto | Q/m³ | Costo por metro cúbico |

---

## Datos de salida esperados

| Resultado | Descripción |
|---|---|
| Volumen | Metros cúbicos de concreto necesarios |
| Peso | Kilogramos estimados (densidad concreto: 2,400 kg/m³) |
| Costo total | Quetzales totales |
| Clasificación | "Zapata pequeña" (<1 m³), "Zapata mediana" (1–5 m³), "Zapata grande" (>5 m³) |

---

## Parte 1 — Diseño Top-Down (a mano o en papel)

Antes de escribir código, completa este árbol de funciones.
Para cada función escribe su **nombre**, **qué recibe** y **qué retorna**.

```
main()
├── ________________()    → recibe: ___________  retorna: ___________
├── ________________()    → recibe: ___________  retorna: ___________
├── ________________()    → recibe: ___________  retorna: ___________
├── ________________()    → recibe: ___________  retorna: ___________
└── ________________()    → recibe: ___________  retorna: ___________
```

**Criterio:** ¿Cada función hace UNA sola cosa?
Si una función calcula Y TAMBIÉN imprime, divídela en dos.

---

## Parte 2 — Implementación en Python

Crea el archivo `ejercicio_zapata.py` con las funciones de tu árbol.

**Requisitos de código:**
- Cada función tiene exactamente una responsabilidad
- `main()` solo llama funciones, no hace cálculos directos
- Las funciones de cálculo no usan `print()`, solo `return`
- La única función que usa `print()` extensivamente es `mostrar_reporte()`

---

## Parte 3 — La Descripción (la más importante)

Una vez que tu código funciona, escribe una descripción del sistema
como si se la explicaras a alguien que nunca lo ha visto.

Esta descripción debe ser **tan clara y completa** que una persona
(o una IA como v0) pueda construir la interfaz sin hacerte preguntas.

### Formato que debe seguir tu descripción:

```
NOMBRE DEL SISTEMA:
[Una oración que dice qué hace el sistema]

EL USUARIO INGRESA:
- [dato 1]: descripción y unidad
- [dato 2]: descripción y unidad
- [dato N]: descripción y unidad

EL SISTEMA CALCULA Y MUESTRA:
- [resultado 1]: cómo se calcula y en qué unidad
- [resultado 2]: cómo se calcula y en qué unidad
- [resultado N]: descripción

COMPORTAMIENTO ESPECIAL:
- [regla de negocio 1]: qué pasa cuando X
- [regla de negocio 2]: qué pasa cuando Y

APARIENCIA ESPERADA:
- [descripción visual del reporte o pantalla]
```

---

## Criterio de evaluación de la descripción

Una buena descripción cumple con esto:

| Criterio | Sí / No |
|---|---|
| Dice exactamente qué hace el sistema en una oración | |
| Lista todos los inputs con sus unidades | |
| Explica cómo se calcula cada output | |
| Describe qué pasa en casos especiales (ej. volumen = 0) | |
| Una persona sin contexto la podría entender | |
| Una IA podría generar la interfaz sin preguntar nada | |

---

## Ejemplo de descripción mala vs. buena

**Descripción mala:**
> "Un programa que calcula el costo de una zapata de concreto."

**Descripción buena:**
> "Sistema web para calcular el volumen y costo de concreto de una zapata
> rectangular. El usuario ingresa largo (m), ancho (m), espesor (m) y precio
> del concreto (Q/m³). El sistema calcula el volumen multiplicando las tres
> dimensiones, el peso usando densidad de 2,400 kg/m³, y el costo
> multiplicando volumen × precio. Clasifica la zapata como pequeña (<1 m³),
> mediana (1–5 m³) o grande (>5 m³). El reporte final muestra cada valor
> en su propia tarjeta, con la clasificación resaltada en azul."

¿Cuál de las dos le darías a v0 para que genere la pantalla?

---

## Entrega

1. Árbol top-down completado (foto o texto)
2. Archivo `ejercicio_zapata.py` funcionando
3. Tu descripción del sistema siguiendo el formato de la Parte 3
