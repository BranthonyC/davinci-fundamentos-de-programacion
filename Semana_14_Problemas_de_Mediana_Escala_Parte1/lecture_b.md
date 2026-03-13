# Semana 14 - Clase B: Diseño + Primeras Funciones

## Estructura de Datos

```python
# Datos del proyecto
proyecto = {
    "nombre": "Casa en Guatemala",
    "area_m2": 120,
    "num_pisos": 2,
    "zona_sismica": 2,
    "acabado": "medio",
}

# Precios unitarios
precios = {
    "concreto_m3": 1500,
    "acero_kg": 25,
    "block_m2": 80,
    "mortero_saco": 50,
    "pintura_m2": 25,
    "azulejo_m2": 150,
    "electricidad_m2": 30,
    "plomeria_m2": 40,
}
```

---

## Funciones Implementadas

```python
import math

def area_losa(area_m2):
    """Área de losa principal."""
    return area_m2

def altura_total(num_pisos, altura_piso=3.2):
    """Altura total de la edificación."""
    return num_pisos * altura_piso

def perimetro_estimado(area_m2):
    """Perímetro estimado (asumiendo forma cuadrada)."""
    lado = math.sqrt(area_m2)
    return 4 * lado

def volumen_cimientos(perimetro, profundidad=0.8, ancho=0.4):
    """Volumen de cimientos."""
    return perimetro * profundidad * ancho

def area_paredes(perimetro, altura):
    """Área total de paredes."""
    return perimetro * altura

def costo_partida(cantidad, precio_unitario, factor_indirecto=1.0):
    """Calcula costo de partida con indirectos."""
    return cantidad * precio_unitario * factor_indirecto
```

---

## Próxima Semana

Implementar TODAS las partidas y generar presupuesto completo.
