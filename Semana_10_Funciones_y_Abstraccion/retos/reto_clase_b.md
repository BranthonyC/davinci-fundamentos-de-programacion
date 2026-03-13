# Retos Clase B - Semana 10: Biblioteca de Fórmulas de Ingeniería

## Objetivo
**Construir un conjunto (biblioteca) de funciones reutilizables para cálculos civiles comunes.**

---

## Tu Tarea: Implementar 5 Funciones

### Función 1: Área de Círculo
```python
import math

def area_circulo(radio):
    """Calcula área de círculo.
    
    Aplicación civil: tanques, columnas circulares, pozos
    
    Args:
        radio: radio en metros
    
    Returns:
        float: área en m²
    """
    # Implementa aquí
    pass
```

**Prueba:** 
```python
assert area_circulo(2) == math.pi * 4
```

---

### Función 2: Área de Rectángulo
```python
def area_rectangulo(base, altura):
    """Calcula área de rectángulo.
    
    Aplicación civil: secciones de vigas, losas, muros
    
    Args:
        base: en metros
        altura: en metros
    
    Returns:
        float: área en m²
    """
    # Implementa aquí
    pass
```

**Prueba:**
```python
assert area_rectangulo(5, 3) == 15
```

---

### Función 3: Volumen de Prisma
```python
def volumen_prisma(area_base, altura):
    """Calcula volumen de cualquier prisma.
    
    Aplicación civil: losas, columnas, muros
    
    Args:
        area_base: área de la base en m²
        altura: altura en metros
    
    Returns:
        float: volumen en m³
    """
    # Implementa aquí
    pass
```

**Prueba:**
```python
# Volumen losa: 10m × 8m × 0.15m
area = area_rectangulo(10, 8)
vol = volumen_prisma(area, 0.15)
assert vol == 12.0
```

---

### Función 4: Peso de Concreto
```python
def peso_concreto(volumen_m3, densidad=2400):
    """Calcula peso de concreto.
    
    Aplicación civil: calcular carga estructural
    
    Args:
        volumen_m3: volumen en m³
        densidad: densidad del concreto (default: 2400 kg/m³)
    
    Returns:
        float: peso en kilogramos
    """
    # Implementa aquí
    pass
```

**Prueba:**
```python
assert peso_concreto(1) == 2400
assert peso_concreto(5) == 12000
```

---

### Función 5: Verificar Especificación
```python
def resistencia_cumple(fc_obtenido, fc_minimo=210):
    """Verifica si f'c cumple especificación.
    
    Aplicación civil: control de calidad de concreto
    
    Args:
        fc_obtenido: resistencia medida (kg/cm²)
        fc_minimo: resistencia mínima especificada (default: 210)
    
    Returns:
        bool: True si cumple, False si no
    """
    # Implementa aquí
    pass
```

**Prueba:**
```python
assert resistencia_cumple(245) == True
assert resistencia_cumple(185) == False
assert resistencia_cumple(210) == True
```

---

## Ahora: Usa tu Biblioteca

Una vez implementadas todas las funciones, úsalas JUNTAS para resolver este problema:

### Problema: Presupuesto de Losa

Se va a fundir una losa de concreto:
- Dimensiones: 10m × 8m × 0.15m
- Densidad: 2400 kg/m³
- Precio del concreto: Q1,500/m³
- f'c especificado: 210 kg/cm²
- f'c obtenido en prueba: 245 kg/cm²

**Calcula y reporte:**
1. Área de losa
2. Volumen total
3. Peso total
4. Costo total
5. ¿Cumple especificación?

```python
# Solución (usando tu biblioteca)

print("LOSA DE CONCRETO")
print("-" * 50)

# Dimensiones
largo = 10
ancho = 8
espesor = 0.15
precio_m3 = 1500

# 1. Área
area = area_rectangulo(largo, ancho)
print(f"Área: {area} m²")

# 2. Volumen
volumen = volumen_prisma(area, espesor)
print(f"Volumen: {volumen} m³")

# 3. Peso
peso = peso_concreto(volumen)
print(f"Peso: {peso:,.0f} kg")

# 4. Costo
costo = volumen * precio_m3
print(f"Costo: Q {costo:,.2f}")

# 5. Verificar especificación
fc_obtenido = 245
cumple = resistencia_cumple(fc_obtenido)
print(f"Cumple especificación: {cumple}")

print("-" * 50)
```

**Salida esperada:**
```
LOSA DE CONCRETO
──────────────────────────────────────────────
Área: 80 m²
Volumen: 12.0 m³
Peso: 28,800 kg
Costo: Q 18,000.00
Cumple especificación: True
──────────────────────────────────────────────
```

---

## Envío

**Archivo:** `week10_biblioteca_civil.py`

Debe contener:
- 5 funciones implementadas
- Pruebas de cada función (asserts)
- Solución del problema de la losa
- Docstrings profesionales
