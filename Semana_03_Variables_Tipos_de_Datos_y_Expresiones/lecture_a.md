# Variables, Tipos de Datos y Expresiones

## ¿Qué es una Variable?

Una **variable** es como una **carpeta etiquetada** donde guardas información.

**Analogía de la obra:**

```
Tu escritorio en el sitio de obra:

┌─────────────────────────┐
│ Carpeta: "Dimensiones"  │
│ Contenido: 10 m, 15 m   │
└─────────────────────────┘

┌─────────────────────────┐
│ Carpeta: "Presupuesto"  │
│ Contenido: 250,000 Q    │
└─────────────────────────┘
```

En Python:

```python
dimensiones = [10, 15]  # Una lista
presupuesto = 250000    # Un número
```

---

## Crear y Usar Variables

```python
# Crear una variable
ancho = 10  # Asignar un valor

# Usar la variable
largo = 15
area = ancho * largo

# Mostrar
print(f"Área: {area} m²")
```

**Reglas para nombrar variables:**
- Usa nombres **descriptivos** (no "x", usa "ancho")
- Sin espacios (usa `ancho_lote` no `ancho lote`)
- Sin números al inicio (no `2largo`)
- Python es sensible a mayúsculas (`Ancho` ≠ `ancho`)

---

## Tipos de Datos: El Contenido de la Carpeta

### 1. **int** (Entero)
Números sin decimales.

```python
pisos = 5           # Número de pisos
columnas = 20       # Número de columnas
valor = -100        # Puede ser negativo
```

**Usos en ingeniería:**
- Número de elementos (ladrillos, vigas, columnas)
- Cantidades discretas
- Años, meses

### 2. **float** (Decimal)
Números con decimales.

```python
largo = 10.5        # metros
diametro = 0.30     # metros (columna)
precio = 3500.75    # Quetzales
```

**Usos en ingeniería:**
- Dimensiones (con precisión)
- Áreas, volúmenes
- Precios, costos
- Resistencias (kg/cm², MPa)

### 3. **str** (Texto)
Texto entre comillas.

```python
proyecto = "Edificio Central"
material = "Concreto f'c 210"
ingeniero = "Carlos López"
```

**Usos en ingeniería:**
- Nombres de proyectos
- Tipos de materiales
- Especificaciones
- Direcciones

### 4. **bool** (Booleano)
Solo dos valores: `True` o `False`.

```python
cumple_norma = True      # El material cumple
es_seguro = False        # No es seguro
aprobado = True          # Inspección aprobada
```

**Usos en ingeniería:**
- Verificaciones (¿cumple? ¿pasa? ¿es seguro?)
- Banderas (sí/no)

---

## Ejemplo de Proyecto: Ficha Técnica

Imagina que tienes un proyecto y necesitas almacenar todos sus datos:

```python
# ===== INFORMACIÓN DEL PROYECTO =====
nombre_proyecto = "Urbanización El Sauce"       # str
ubicacion = "Mixco, Guatemala"                  # str
area_total = 5000.75                            # float (m²)
numero_lotes = 50                               # int
precio_por_m2 = 3500.0                          # float (Q)

# ===== ESPECIFICACIONES TÉCNICAS =====
concreto_minimo = 210                           # int (kg/cm²)
cumple_norma = True                             # bool
ingeniero_responsable = "Ing. María García"     # str

# ===== CÁLCULOS =====
precio_total = area_total * precio_por_m2
area_por_lote = area_total / numero_lotes

# ===== MOSTRAR FICHA =====
print(f"Proyecto: {nombre_proyecto}")
print(f"Ubicación: {ubicacion}")
print(f"Área total: {area_total} m²")
print(f"Número de lotes: {numero_lotes}")
print(f"Área por lote: {area_por_lote:.2f} m²")
print(f"Precio por m²: Q {precio_por_m2:,.2f}")
print(f"Precio total: Q {precio_total:,.2f}")
print(f"Cumple norma: {cumple_norma}")
print(f"Ingeniero: {ingeniero_responsable}")
```

---

## Conversión Entre Tipos (Casting)

A veces necesitas convertir un tipo a otro:

```python
# str → int/float
valor_texto = "250"
valor_numero = int(valor_texto)  # Ahora es 250 (int)
print(valor_numero + 50)  # 300

# float → int
altura = 3.75
altura_entera = int(altura)  # 3 (se trunca)

# int/float → str
numero = 100
texto = str(numero)  # "100"
print("Cantidad: " + texto + " m")  # Concatenación

# Útil en input():
ancho = float(input("Ancho (m): "))  # input() siempre devuelve str
```

---

## Operadores con Diferentes Tipos

### Con números (int y float):

```python
a = 10
b = 3

a + b    # 13 (suma)
a - b    # 7  (resta)
a * b    # 30 (multiplicación)
a / b    # 3.333... (división)
a ** b   # 1000 (potencia: 10^3)
a % b    # 1 (módulo: resto)
a // b   # 3 (división entera)
```

### Con texto (str):

```python
material = "Concreto"
especificacion = " f'c 210"

material + especificacion  # "Concreto f'c 210" (concatenación)
material * 2               # "ConcrtoConcreto" (repetición)
len(material)              # 8 (longitud)
```

### Comparaciones (resultado: bool):

```python
10 > 5         # True
10 == 10       # True (igualdad)
10 != 5        # True (desigualdad)
210 >= 210     # True (mayor o igual)
```

---

## Prioridad de Operadores

```
1. Paréntesis ( )
2. Potencias **
3. *, /, //, %
4. +, -
5. Comparaciones (>, <, ==, etc.)
```

**Ejemplo:**

```python
area = 10 + 5 * 3     # ¿10 + 15 = 25? O ¿(10+5)*3 = 45?
                      # Respuesta: 25 (primero multiplica 5*3)

area = (10 + 5) * 3   # Ahora: 15 * 3 = 45
```

---

## Expresiones Útiles en Ingeniería

```python
# Calcular área de un rectángulo
ancho = 10.5
largo = 15.25
area = ancho * largo
print(f"Área: {area:.2f} m²")

# Calcular presupuesto
items = 100
costo_unitario = 50.0
subtotal = items * costo_unitario
iva = subtotal * 0.12
total = subtotal + iva
print(f"Subtotal: Q {subtotal:,.2f}")
print(f"IVA: Q {iva:,.2f}")
print(f"Total: Q {total:,.2f}")

# Calcular factor de seguridad
carga_actuante = 50000  # kg
capacidad = 75000       # kg
factor_seguridad = capacidad / carga_actuante
print(f"Factor de seguridad: {factor_seguridad:.2f}")
```

---

## Resumen

- ✓ Una **variable** = carpeta etiquetada con datos
- ✓ **Tipos de datos:** int (enteros), float (decimales), str (texto), bool (verdadero/falso)
- ✓ **Nombres descriptivos** hacen el código legible
- ✓ Puedes **convertir tipos** con int(), float(), str()
- ✓ **Operadores** funcionan diferente según el tipo
- ✓ **Prioridad** importa: *, /, +, - (como matemática)

---

## Próxima Clase

Aprenderemos a **obtener datos del usuario** con `input()` y hacer **decisiones** con `if/else`.

