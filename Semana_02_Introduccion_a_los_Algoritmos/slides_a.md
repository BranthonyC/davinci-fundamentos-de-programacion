# Diapositivas: ¿Qué es un Algoritmo?

---

## Diapositiva 1: Algoritmo = Procedimiento

### En la Vida Real

```
Receta de cocina:
1. Medir ingredientes
2. Mezclar en orden
3. Cocinar a temperatura X
4. Resultado: plato delicioso
```

### En Ingeniería Civil

```
Procedimiento de mezcla de concreto:
1. Medir agua: 180 L
2. Agregar cemento: 420 kg
3. Mezclar 2 minutos
4. Agregar agregados
5. Mezclar 5 minutos
6. Resultado: concreto listo
```

---

## Diapositiva 2: Algoritmo = Pasos Exactos en Orden

```
SIN ORDEN:          CON ORDEN:
Grava              Agua
Agua               Cemento
Cemento            Arena
Arena              Grava

❌ Concreto malo    ✓ Concreto bueno
```

**El ORDEN importa.**

---

## Diapositiva 3: Algoritmo en Programación

```python
# Algoritmo: Calcular volumen de columna

# Paso 1: Obtener datos
diametro = 0.30

# Paso 2: Calcular radio
radio = diametro / 2

# Paso 3: Aplicar fórmula
volumen = 3.14 * (radio ** 2) * altura

# Paso 4: Mostrar resultado
print(volumen)
```

**Cada línea = un paso del algoritmo**

---

## Diapositiva 4: Características de un Buen Algoritmo

| Característica | Malo | Bueno |
|---|---|---|
| **Preciso** | "Agrega cemento" | "Agrega 420 kg de cemento" |
| **Completo** | Falta un paso | Todos los pasos están |
| **Ordenado** | Grava antes de agua | Agua, cemento, arena, grava |
| **Finito** | Ciclo infinito | Termina en algún punto |

---

## Diapositiva 5: Aplicación: Verificar Concreto

```
Entrada: f'c medido = 215 kg/cm²

Algoritmo:
1. ¿f'c >= 210?
2. SÍ → APROBADO
3. NO → RECHAZADO

Salida: APROBADO
```

---

## Diapositiva 6: Algoritmo Complejo: Diseño de Mezcla

```
Entrada:
- f'c deseado
- Slump deseado

Pasos:
1. Calcular w/c según f'c
2. Calcular agua según slump
3. Calcular cemento
4. Calcular arena y grava
5. Verificar consistencia
6. Ajustar si es necesario

Salida:
- kg de cemento
- kg de arena
- kg de grava
- kg de agua
```

---

## Diapositiva 7: Algoritmos Comunes en Ingeniería

| Algoritmo | Entrada | Salida |
|---|---|---|
| Cálculo de área | Dimensiones | m² |
| Diseño de mezcla | f'c, slump | Cantidades de materiales |
| Verificación de carga | Carga, capacidad | PASA/FALLA |
| Presupuesto | Precios | Q total |

---

## Diapositiva 8: La Próxima Clase

### Flowcharts & Pseudocódigo

```
Pseudocódigo:          Flowchart:
SI...ENTONCES...    ┌──────┐
MIENTRAS...         │¿Condición?
IMPRIMIR            └──┬───┘
```

Formas de **dibujar y describir** algoritmos.

