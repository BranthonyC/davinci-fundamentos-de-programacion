# Problemas de Mediana Escala — Parte 1
### De funciones aisladas a sistemas completos

---

## La pregunta que conecta todo

En la clase anterior aprendiste diseño top-down y bottom-up.
Ahora la pregunta es: **¿para qué sirve tener un diseño claro antes de programar?**

Hay dos respuestas:

1. **Para programar mejor** — el código queda organizado, legible y sin repetición
2. **Para describir mejor** — si puedes explicar cada función con una oración, puedes explicar el sistema completo con un párrafo

La segunda respuesta es la que abre una puerta enorme en 2026:
> **Una buena descripción de un sistema = un prompt efectivo para generar un prototipo con IA**

---

## ¿Qué es un problema de mediana escala?

Un problema de mediana escala tiene estas características:

| Característica | Escala pequeña | **Mediana escala** |
|---|---|---|
| Funciones | 0–1 | 3–6 |
| Flujo | Lineal | Orquestado por `main()` |
| Responsabilidades | Todo en un bloque | Cada función hace UNA cosa |
| Entrada/Salida | Directa | Separada del procesamiento |
| Descripción | Una línea | Un párrafo estructurado |

---

## El árbol de diseño top-down

Antes de escribir una línea de código, dibujamos el árbol de funciones.

**Problema ejemplo:** Analizar una sección transversal rectangular de concreto para una columna.

```
main()
├── pedir_dimensiones()        → obtiene base y altura del usuario
├── pedir_carga()              → obtiene la carga aplicada en kN
├── calcular_area(b, h)        → retorna área en cm²
├── calcular_peso(b, h, l)     → retorna peso en kg (con longitud 1m por defecto)
├── verificar_capacidad(a, c)  → retorna True/False según carga vs. área
└── mostrar_reporte(...)       → imprime todos los resultados
```

**Regla del diseño top-down:**
- Primero defines QUÉ hace cada función (nombre + propósito)
- Luego defines CÓMO (el cuerpo de cada función)
- `main()` siempre es la última que "se llena"

---

## El ejemplo resuelto

Ver archivo: `ejemplo_resuelto.py`

Ese código implementa exactamente el árbol de arriba.
Cada función tiene una responsabilidad y un retorno claro.

---

## La conexión con la descripción para IA

Cuando tienes el diseño top-down completo, ya tienes la descripción del sistema.
Solo necesitas convertir el árbol en lenguaje natural:

### Del árbol al párrafo:

```
main()
├── pedir_dimensiones()     → "el usuario ingresa base y altura en cm"
├── pedir_carga()           → "el usuario ingresa la carga en kN"
├── calcular_area()         → "el sistema calcula el área de la sección"
├── calcular_peso()         → "el sistema estima el peso propio"
├── verificar_capacidad()   → "el sistema indica si la sección es adecuada"
└── mostrar_reporte()       → "se muestran los resultados en un reporte"
```

**Descripción resultante (lista para v0 u otra IA):**

```
Crear una aplicación para analizar secciones rectangulares de concreto.
El usuario ingresa:
- Base de la sección (cm)
- Altura de la sección (cm)
- Carga aplicada (kN)

El sistema calcula:
- Área de la sección transversal (cm²)
- Peso propio estimado (kg)
- Si la sección es estructuralmente adecuada para la carga

Mostrar un reporte con los resultados. Si la sección es adecuada, resaltar
en verde. Si no lo es, resaltar en rojo con una advertencia.
```

### ¿Por qué esta descripción es buena?

Una buena descripción para IA tiene tres partes:
1. **Qué es** el sistema (una oración)
2. **Qué entra** (lista de inputs con unidades)
3. **Qué sale** (lista de outputs + comportamiento visual)

Una descripción pobre dice: *"un programa que calcula cosas de columnas"*
Una descripción buena dice exactamente lo de arriba.

---

## La regla de oro

> **Si no puedes describir una función en una oración, todavía no entiendes lo que debe hacer.**

Esto aplica igual para funciones Python y para prompts de IA.
El diseño top-down te entrena para pensar así.

---

## Lo que viene después de esta clase

1. Practican el diseño top-down con el ejercicio de esta clase
2. Escriben su propia descripción del sistema
3. En una clase futura: usan esa descripción en v0 para generar un prototipo

El objetivo no es que v0 haga el trabajo — es que **la descripción sea tan precisa que v0 pueda entenderla**.
Si v0 genera algo incorrecto, el problema está en la descripción, no en la IA.
Eso los entrena a pensar con precisión.

---

## Resumen de la clase

| Concepto | Definición corta |
|---|---|
| Problema de mediana escala | 3–6 funciones con responsabilidades únicas |
| `main()` | Función coordinadora, no hace cálculos |
| Diseño top-down | Definir funciones antes de implementarlas |
| Buena descripción | Qué es + qué entra + qué sale |
| v0 / IA generativa | Herramienta que convierte descripciones en prototipos |
