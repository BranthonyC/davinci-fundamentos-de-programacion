# Retos Clase A - Semana 10: Del Cálculo Repetido a la Función

## Reto: Refactorizar Código Repetido

### El Problema
Tienes este código que calcula peso de 5 vigas diferentes:

```python
# Viga 1
largo1 = 5
ancho1 = 0.25
alto1 = 0.40
densidad = 2400

area1 = ancho1 * alto1
volumen1 = area1 * largo1
peso1 = volumen1 * densidad
print(f"Viga 1: {peso1} kg")

# Viga 2
largo2 = 6
ancho2 = 0.25
alto2 = 0.40

area2 = ancho2 * alto2
volumen2 = area2 * largo2
peso2 = volumen2 * densidad
print(f"Viga 2: {peso2} kg")

# Viga 3... (etc, código repetido 5 veces)
```

**Problemas:**
- Código repetido 5 veces
- Si cambias la fórmula, cambiar en 5 lugares
- Difícil de mantener

### Tu Tarea

**Paso 1:** Identifica las 8 líneas de código repetido.

**Paso 2:** Conviértelo en UNA FUNCIÓN:

```python
def peso_viga(largo, ancho, alto, densidad=2400):
    """Calcula peso de viga rectangular.
    
    Args:
        largo: en metros
        ancho: en metros  
        alto: en metros
        densidad: kg/m³ (default: 2400)
    
    Returns:
        Peso en kg
    """
    # Tu código aquí
    pass
```

**Paso 3:** Ahora úsala para todas las vigas:

```python
# Datos de vigas
vigas = [
    (5, 0.25, 0.40),
    (6, 0.25, 0.40),
    (7, 0.30, 0.50),
    (5.5, 0.25, 0.45),
    (8, 0.35, 0.50),
]

# Usar la función
for i, (l, a, a_alto) in enumerate(vigas, 1):
    peso = peso_viga(l, a, a_alto)
    print(f"Viga {i}: {peso:.1f} kg")
```

**Resultado esperado:**
```
Viga 1: 600.0 kg
Viga 2: 720.0 kg
Viga 3: 1260.0 kg
Viga 4: 810.0 kg
Viga 5: 1680.0 kg
```

---

## Bonus: Múltiples funciones

Una vez tengas `peso_viga()`, agrega:

```python
def costo_viga(largo, ancho, alto, precio_m3=1500, densidad=2400):
    """Calcula costo de viga basado en peso."""
    peso = peso_viga(largo, ancho, alto, densidad)
    costo = (peso / 1000) * (precio_m3 / 2400)  # Aproximación
    return costo

# Ahora calcular costo de todas las vigas
for i, (l, a, a_alto) in enumerate(vigas, 1):
    p = peso_viga(l, a, a_alto)
    c = costo_viga(l, a, a_alto)
    print(f"Viga {i}: {p:.1f} kg, Costo: Q {c:,.2f}")
```

---

## Lo que Aprenderás

✓ Identificar código repetido
✓ Convertirlo en función
✓ Parámetros y return
✓ Documentación (docstring)
✓ Reutilización elegante
