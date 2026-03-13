# Semana 10 - Clase A: Funciones y Abstracción

## Hook Motivador
**"Las funciones son como las fórmulas que usas en ingeniería: las escribes una vez y las aplicas a cualquier problema. A = π·r² ya es una función."**

Si tuvieras que calcular el área de 50 círculos de diferentes radios:
- **Sin función**: escribir las mismas 3 líneas de código 50 veces = 150 líneas de código repetido
- **Con función**: escribir la función 1 vez, llamarla 50 veces = limpio, profesional

---

## Analógica: Fórmulas en Ingeniería Civil

### Volumen de un Cilindro
En ingeniería, escribimos la fórmula UNA VEZ:

**V = π × r² × h**

Luego la usamos para cualquier cilindro:
- Columna circular: r=0.25m, h=3.2m
- Tanque de agua: r=2m, h=4m
- Pozo: r=0.5m, h=10m

### En Código: Sin Función (Mal)
```python
# Columna
radio1 = 0.25
altura1 = 3.2
volumen1 = 3.14159 * (radio1 ** 2) * altura1
print(f"Columna: {volumen1} m³")

# Tanque
radio2 = 2
altura2 = 4
volumen2 = 3.14159 * (radio2 ** 2) * altura2
print(f"Tanque: {volumen2} m³")

# Pozo
radio3 = 0.5
altura3 = 10
volumen3 = 3.14159 * (radio3 ** 2) * altura3
print(f"Pozo: {volumen3} m³")
```

**Problemas:**
- Código repetido 3 veces
- Si hay error en la fórmula, hay que corregir en 3 lugares
- Si queremos 50 cilindros = 150 líneas

### En Código: Con Función (Bien)
```python
import math

def volumen_cilindro(radio, altura):
    """Calcula el volumen de un cilindro.
    
    Args:
        radio: en metros
        altura: en metros
    
    Returns:
        Volumen en m³
    """
    return math.pi * (radio ** 2) * altura

# Usar la función para cualquier cilindro
print(f"Columna: {volumen_cilindro(0.25, 3.2):.4f} m³")
print(f"Tanque: {volumen_cilindro(2, 4):.4f} m³")
print(f"Pozo: {volumen_cilindro(0.5, 10):.4f} m³")
```

**Ventajas:**
- Escribes la fórmula UNA VEZ
- La usas 50 veces simplemente llamándola
- Cambios se hacen en un lugar
- Código limpio y profesional

---

## Anatomía de una Función

```python
def volumen_cilindro(radio, altura):
    """Calcula el volumen de un cilindro.
    
    Args:
        radio: en metros
        altura: en metros
    
    Returns:
        Volumen en m³
    """
    return math.pi * (radio ** 2) * altura

# PARTES:
# 1. def         → palabra clave "define una función"
# 2. nombre      → volumen_cilindro (qué hace la función)
# 3. parámetros  → (radio, altura) - lo que RECIBE
# 4. docstring   → """...""" - documentación de ingeniería
# 5. cuerpo      → return math.pi * ... - el cálculo
# 6. return      → devuelve el resultado
```

---

## Parámetros y Return

### Sin parámetros
```python
def especificacion_minima_fc():
    """Retorna especificación estándar de resistencia."""
    return 210  # kg/cm²

fc_min = especificacion_minima_fc()
print(f"Mínimo: {fc_min} kg/cm²")
```

### Con parámetros (entrada)
```python
def volumen_losa(largo, ancho, espesor):
    """Calcula volumen de losa de concreto.
    
    Args:
        largo: en metros
        ancho: en metros
        espesor: en metros
    
    Returns:
        Volumen en m³
    """
    return largo * ancho * espesor

# Llamar con argumentos
vol = volumen_losa(10, 8, 0.15)
print(f"Volumen: {vol} m³")
```

### Con return (salida)
```python
def costo_concreto(volumen_m3, precio_m3=1500):
    """Calcula costo de concreto.
    
    Args:
        volumen_m3: volumen en m³
        precio_m3: precio por m³ (default: Q1500)
    
    Returns:
        Costo total en quetzales
    """
    return volumen_m3 * precio_m3

# Sin especificar precio (usa default)
costo1 = costo_concreto(5)
print(f"Costo: Q {costo1}")

# Especificando precio
costo2 = costo_concreto(5, 1800)
print(f"Costo con otro precio: Q {costo2}")
```

---

## Docstrings: Especificaciones Técnicas

Un docstring es como las "especificaciones técnicas" de ingeniería:

```python
def area_trapecio(base1, base2, altura):
    """Calcula el área de un trapecio.
    
    Fórmula: A = ((b1 + b2) / 2) × h
    
    Args:
        base1: base mayor en metros
        base2: base menor en metros
        altura: altura en metros
    
    Returns:
        float: área en m²
    
    Ejemplo:
        >>> area_trapecio(5, 3, 2)
        8.0
    
    Notas:
        - Funciona con cualquier unidad (metros, cm, etc.)
        - Aplicación: calcular áreas de cimentaciones trapezoidales
    """
    return ((base1 + base2) / 2) * altura
```

**Partes de un buen docstring:**
1. **Descripción breve** - qué hace
2. **Fórmula** - la matemática
3. **Args** - parámetros esperados
4. **Returns** - qué devuelve
5. **Ejemplo** - cómo usarla
6. **Notas** - aplicaciones de ingeniería

---

## Ejemplos Prácticos: Biblioteca de Funciones Civiles

### 1. Área de un Rectángulo
```python
def area_rectangulo(base, altura):
    """Área de un rectángulo (sección transversal de viga, losa, etc.)."""
    return base * altura
```

### 2. Área de un Trapecio
```python
def area_trapecio(base1, base2, altura):
    """Área de trapecio (cimentación de ancho variable)."""
    return ((base1 + base2) / 2) * altura
```

### 3. Volumen de Prisma
```python
def volumen_prisma(area_base, altura):
    """Volumen de cualquier prisma (columna, losa, etc.)."""
    return area_base * altura
```

### 4. Peso de Concreto
```python
def peso_concreto(volumen_m3, densidad=2400):
    """Peso total de concreto en kg.
    
    Args:
        volumen_m3: volumen en metros cúbicos
        densidad: densidad del concreto (default: 2400 kg/m³)
    
    Returns:
        Peso en kilogramos
    """
    return volumen_m3 * densidad
```

### 5. Verificación de Especificación
```python
def cumple_especificacion(valor, minimo):
    """Verifica si un valor cumple especificación mínima.
    
    Args:
        valor: valor medido
        minimo: valor mínimo especificado
    
    Returns:
        True si cumple, False si no
    """
    return valor >= minimo
```

---

## Uso Integrado

```python
import math

def area_circulo(radio):
    return math.pi * (radio ** 2)

def volumen_cilindro(radio, altura):
    return area_circulo(radio) * altura

def peso_cilindro(radio, altura, densidad=2400):
    vol = volumen_cilindro(radio, altura)
    return vol * densidad

# Usar la función
radio_tanque = 2.5  # metros
altura_tanque = 3.5  # metros

area = area_circulo(radio_tanque)
volumen = volumen_cilindro(radio_tanque, altura_tanque)
peso = peso_cilindro(radio_tanque, altura_tanque)

print(f"Tanque:")
print(f"  Área base: {area:.2f} m²")
print(f"  Volumen: {volumen:.2f} m³")
print(f"  Peso: {peso:,.0f} kg")
```

---

## Comparación: Antes y Después de Funciones

### Proyecto: Calcular costos de 5 cilindros con especificaciones diferentes

**Sin Funciones (120 líneas):**
```python
# Cilindro 1
radio1 = 0.5
altura1 = 2.0
volumen1 = 3.14159 * (radio1 ** 2) * altura1
costo1 = volumen1 * 1500
print(f"Cilindro 1: {costo1}")

# Cilindro 2
radio2 = 0.6
altura2 = 2.5
volumen2 = 3.14159 * (radio2 ** 2) * altura2
costo2 = volumen2 * 1500
print(f"Cilindro 2: {costo2}")

# ... (Cilindros 3, 4, 5 = más código repetido)
```

**Con Funciones (15 líneas):**
```python
import math

def costo_cilindro(radio, altura, precio_m3=1500):
    volumen = math.pi * (radio ** 2) * altura
    return volumen * precio_m3

cilindros = [(0.5, 2.0), (0.6, 2.5), (0.4, 3.0), (0.7, 2.2), (0.8, 2.8)]

for i, (r, h) in enumerate(cilindros, 1):
    costo = costo_cilindro(r, h)
    print(f"Cilindro {i}: Q {costo:,.2f}")
```

**Resultado:**
- 8× menos código
- Fácil de mantener
- Profesional

---

## Próxima Clase

Semana 10 Clase B: Múltiples parámetros, scope de variables, llamar funciones desde funciones.
