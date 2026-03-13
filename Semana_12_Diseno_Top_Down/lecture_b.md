# Semana 12 - Clase B: Top-Down Completo

## Implementación Paso a Paso

```python
import math

# NIVEL 3: Funciones básicas
def area_rectangulo(base, altura):
    return base * altura

def volumen_cilindro(radio, altura):
    return math.pi * (radio ** 2) * altura

# NIVEL 2: Funciones de partidas
def costo_cimientos(perimetro, profundidad, ancho, precio_m3=1500):
    volumen = perimetro * profundidad * ancho
    return volumen * precio_m3

def costo_columnas(numero, radio, altura, precio_m3=1500):
    volumen_columna = volumen_cilindro(radio, altura)
    volumen_total = volumen_columna * numero
    return volumen_total * precio_m3

# NIVEL 1: Función principal
def presupuesto_casa(area_m2, num_pisos, acabado, precio_m3=1500):
    # Calcular dimensiones (simplificado)
    perimetro = 4 * (area_m2 ** 0.5)
    altura_promedio = num_pisos * 3.2
    
    # Calcular cada partida
    costo_cim = costo_cimientos(perimetro, 0.8, 0.4, precio_m3)
    costo_col = costo_columnas(8, 0.25, altura_promedio, precio_m3)
    
    # ... más partidas
    
    # Total
    costo_total = costo_cim + costo_col  # + más
    
    return {"total": costo_total, "cimientos": costo_cim, "columnas": costo_col}

# Usar
presupuesto = presupuesto_casa(100, 2, "medio")
print(f"Presupuesto: Q {presupuesto['total']:,.2f}")
```

---

## Ventajas

✓ Diseño claro
✓ Implementación ordenada
✓ Fácil agregar nuevas partidas
✓ Profesional
