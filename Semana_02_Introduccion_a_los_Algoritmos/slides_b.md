# Diapositivas: Flowcharts y Pseudocódigo

---

## Diapositiva 1: ¿Qué es Pseudocódigo?

### Código que parece inglés/español

```
Pseudocódigo:      Python:
LEER x      →      x = input()
SI x > 10   →      if x > 10:
IMPRIMIR x  →      print(x)
FIN SI      →      (fin del bloque)
```

**Ventaja:** Lo entiende cualquiera, sin necesidad de saber Python.

---

## Diapositiva 2: Elementos del Pseudocódigo

| Elemento | Pseudocódigo | Python |
|---|---|---|
| Asignar | `x = 10` | `x = 10` |
| Entrada | `LEER x` | `x = input()` |
| Salida | `IMPRIMIR x` | `print(x)` |
| Decisión | `SI...ENTONCES` | `if...else` |
| Ciclo | `MIENTRAS...HACER` | `while...` |

---

## Diapositiva 3: Flowchart - Símbolos

```
Óvalo:          Rectángulo:      Rombo:
┌────┐          ┌────┐           ◇
│INICIO  PROCESO    ¿Decisión?
└────┘          └────┘           ◇

Flecha:         Paralelogramo:
  ↓               ┌────┐
Flujo          │ENTRADA
             └────┘
```

---

## Diapositiva 4: Ejemplo Simple - Verificar Concreto

```
PSEUDOCÓDIGO:          FLOWCHART:

INICIO                 ┌──────┐
  LEER f_c             │INICIO
  SI f_c >= 210        └──┬───┘
    IMPRIMIR "OK"         │
  SINO                     ▼
    IMPRIMIR "FALLA"    ┌──────┐
  FIN SI                │LEER f_c
FIN                     └──┬───┘
                           │
                           ▼
                        ◇ f_c>=210?
                       /╲
                    SÍ/  \NO
                     /    \
                    ▼      ▼
                  [OK]   [FALLA]
                   |      |
                   └──┬───┘
                      ▼
                   ┌──────┐
                   │ FIN  │
                   └──────┘
```

---

## Diapositiva 5: Ejemplo - Decisiones Múltiples

```
ALGORITMO: Determinar w/c

SI f_c <= 175  → w_c = 0.60
SI f_c <= 210  → w_c = 0.57
SI f_c <= 280  → w_c = 0.50
SINO           → w_c = 0.45
```

---

## Diapositiva 6: Ejemplo - Ciclo While

```
PSEUDOCÓDIGO:          FLOWCHART:

INICIO                 ┌──────┐
  total = 0            │INICIO
  MIENTRAS precio≠0:   └──┬───┘
    LEER precio           │
    total += precio       ▼
  FIN MIENTRAS         ┌──────────┐
  IMPRIMIR total       │total = 0 │
FIN                    └──┬───────┘
                          │
                          ▼
                       ◇ precio≠0?
                      /╲
                    SÍ/  \NO
                    /      \
                   ▼        ▼
              [LEER]    [IMPRIMIR]
               │        [total]
               │            │
               └─────┬──────┘
                     ▼
                  ┌──────┐
                  │ FIN  │
                  └──────┘
```

---

## Diapositiva 7: Pasos para Diseñar un Algoritmo

```
1. Define el problema
   ¿Qué necesito?
   
2. Identifica entrada
   ¿Qué datos recibo?
   
3. Define procesos
   ¿Qué cálculos?
   
4. Define salida
   ¿Qué muestro?
   
5. Pseudocódigo
   Describe los pasos
   
6. Flowchart
   Dibuja el flujo
   
7. Código Python
   Implementa
```

---

## Diapositiva 8: Herramientas

```
Draw.io              Lucidchart           Mermaid
(Gratis)            (Freemium)         (Código)

Diagrama visual    Diagrama visual    Escribe código
en línea           en línea           → Diagrama

✓ Fácil            ✓ Profesional      ✓ Versionable
```

