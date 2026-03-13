# Semana 15 - Clase A: Implementación Completa

## Hook
**"Esta semana implementamos el estimador COMPLETO. Al final tendrás un programa que puedes usar en tu carrera."**

---

## Implementar Partida por Partida

### 1. Cimientos
```python
def costo_cimientos(area_m2, perimetro, precio_m3=1500):
    volumen = perimetro * 0.8 * 0.4
    return volumen * precio_m3
```

### 2. Columnas
```python
def costo_columnas(num_pisos, area_m2, precio_m3=1500):
    num_columnas = int(area_m2 / 25)  # aprox
    volumen_columna = 0.3 * 0.3 * 3.2 * num_pisos
    volumen_total = volumen_columna * num_columnas
    return volumen_total * precio_m3
```

### 3. Losas
```python
def costo_losas(num_pisos, area_m2, precio_m3=1500):
    volumen = area_m2 * num_pisos * 0.15  # espesor 15cm
    return volumen * precio_m3
```

### 4. Paredes
```python
def costo_paredes(area_m2, perimetro, num_pisos, precio_block=80, precio_mortero=50):
    altura = num_pisos * 3.2
    area_paredes = perimetro * altura
    bloques = int(area_paredes / (0.20 * 0.15)) * 1.05
    sacos_mortero = int(area_paredes / 5)
    
    costo_bloques = bloques * precio_block
    costo_mortero = sacos_mortero * precio_mortero
    return costo_bloques + costo_mortero
```

### 5. Instalaciones y Acabados
```python
def costo_instalaciones(area_m2, precio_electricidad=30, precio_plomeria=40):
    return area_m2 * (precio_electricidad + precio_plomeria)

def costo_acabados(area_m2, acabado_nivel=2):
    precios_acabado = {1: 50, 2: 100, 3: 150}
    precio = precios_acabado.get(acabado_nivel, 100)
    return area_m2 * precio
```

---

## Función Principal

```python
def estimador_costo_casa(area_m2, num_pisos, acabado_nivel=2):
    """Estima costo completo de casa."""
    
    perimetro = 4 * (area_m2 ** 0.5)
    
    # Calcular cada partida
    cimientos = costo_cimientos(area_m2, perimetro)
    columnas = costo_columnas(num_pisos, area_m2)
    losas = costo_losas(num_pisos, area_m2)
    paredes = costo_paredes(area_m2, perimetro, num_pisos)
    instalaciones = costo_instalaciones(area_m2)
    acabados = costo_acabados(area_m2, acabado_nivel)
    
    # Subtotal
    subtotal = cimientos + columnas + losas + paredes + instalaciones + acabados
    
    # Mano de obra (20% del costo directo)
    mano_obra = subtotal * 0.20
    
    # Total
    total = subtotal + mano_obra
    
    return {
        "cimientos": cimientos,
        "columnas": columnas,
        "losas": losas,
        "paredes": paredes,
        "instalaciones": instalaciones,
        "acabados": acabados,
        "subtotal": subtotal,
        "mano_obra": mano_obra,
        "total": total,
        "costo_m2": total / area_m2,
    }
```

---

## Próxima Clase

Refinar, validar, y generar reportes profesionales.
