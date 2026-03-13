# Tu Primera Herramienta: Python

## Objetivos de Hoy

1. Instalar Python (si no está)
2. Abrir Python y tu primer `print()`
3. Usar Python como calculadora profesional
4. Calcular áreas y volúmenes (aplicación ingenieril)
5. Convertir unidades (muy común en Guatemala)

---

## Paso 1: Python en tu Computadora

### ¿Dónde está Python?

Python probablemente ya está instalado. Verifica:

**En Windows:**
- Abre "Símbolo del sistema" (cmd)
- Escribe: `python --version`
- Si ves algo como "Python 3.10.x" → ¡está instalado!
- Si no, descarga de www.python.org

**En Mac/Linux:**
- Abre Terminal
- Escribe: `python3 --version`

### Tu Primer Programa

Hay varias formas de usar Python:

**Opción 1: Modo Interactivo (rápido, para probar)**
```
$ python3
>>>
```
Aquí escribes comandos y Python responde inmediatamente.

**Opción 2: Archivo .py (profesional)**
Guardas tu código en un archivo (ej: `mi_calculadora.py`) y lo ejecutas.

**Opción 3: IDE (editor visual)**
- VS Code, PyCharm, Thonny (la más fácil para principiantes)

**Para esta clase:** Usaremos **Opción 1** (interactivo) para empezar, luego **Opción 2** (archivos).

---

## Paso 2: Tu Primera Línea de Código - `print()`

`print()` significa: "imprime esto en pantalla"

```python
>>> print("Hola, Ingeniero Civil")
Hola, Ingeniero Civil
```

¿Ves? Escribiste una instrucción, Python la ejecutó.

### Ejercicio 1: Saludo Personal (5 minutos)

En Python interactivo:

```python
>>> print("Mi nombre es...")  # escribe tu nombre
>>> print("Estudio en...")     # escribe tu universidad
>>> print("Quiero aprender Python porque...")  # completa
```

**¿Por qué?** Porque así verificas que Python funciona y entiendes que `print()` muestra texto en pantalla.

---

## Paso 3: Python como Calculadora

Python puede hacer **cualquier operación matemática**:

| Operación | Símbolo | Ejemplo |
|---|---|---|
| Suma | + | `10 + 5` = 15 |
| Resta | - | `10 - 5` = 5 |
| Multiplicación | * | `10 * 5` = 50 |
| División | / | `10 / 5` = 2.0 |
| Potencia | ** | `2 ** 3` = 8 (2 elevado a 3) |
| Módulo (residuo) | % | `10 % 3` = 1 |

### Ejemplo Ingenieril: Área de un Lote Rectangular

**Problema:** Tienes un terreno de 10 metros de ancho y 15 metros de largo. ¿Cuál es su área?

**Fórmula:** Área = ancho × largo

**Sin Python:**
- Saca calculadora
- Escribe: 10 × 15 = 150 m²
- Apunta el resultado en una libreta

**Con Python:**

```python
>>> 10 * 15
150
```

**O más claro (lo que haremos en archivos):**

```python
ancho = 10
largo = 15
area = ancho * largo
print(f"Área del lote: {area} m²")
```

**Output:**
```
Área del lote: 150 m²
```

### Ejercicio 2: Calcula el Área de Tres Lotes (10 minutos)

En Python:

```python
# Lote 1
print("Lote 1:")
print(25.5 * 40)

# Lote 2
print("Lote 2:")
print(18.0 * 22.5)

# Lote 3
print("Lote 3:")
print(33.3 * 50)
```

**¿Qué ves?** Python hace la multiplicación sin que tengas que tocar calculadora.

---

## Paso 4: Aplicación: Conversión de Unidades

En Guatemala, algunos materiales vienen en pies (ft) pero los planos están en metros (m).

**Equivalencia:** 1 pie = 0.3048 metros

### Ejemplo: Convertir 100 pies a metros

**Sin Python:**
- Calculadora: 100 × 0.3048 = 30.48 m
- Apunta el resultado

**Con Python:**

```python
>>> pies = 100
>>> metros = pies * 0.3048
>>> print(f"{pies} pies = {metros} metros")
100 pies = 30.48 metros
```

### Conversiones Útiles para Ingeniería Civil

| De | A | Factor |
|---|---|---|
| Pies (ft) | Metros (m) | × 0.3048 |
| Acres | m² | × 4046.86 |
| Kilogramos/cm² | MPa | × 0.0981 |
| Toneladas | Kilogramos | × 1000 |
| Galones (US) | Litros | × 3.785 |

### Ejercicio 3: Conversión de Medidas (15 minutos)

Crea un pequeño programa de conversión:

```python
# Conversión de unidades comunes

# 1. Pies a metros
pies = 50
metros = pies * 0.3048
print(f"{pies} pies = {metros:.4f} metros")

# 2. Acres a m²
acres = 2.5
metros_cuadrados = acres * 4046.86
print(f"{acres} acres = {metros_cuadrados:.2f} m²")

# 3. kg/cm² a MPa
resistencia_kg_cm2 = 210
resistencia_mpa = resistencia_kg_cm2 * 0.0981
print(f"Concreto f'c = {resistencia_kg_cm2} kg/cm² = {resistencia_mpa:.2f} MPa")

# 4. Toneladas a kg
toneladas = 5
kilogramos = toneladas * 1000
print(f"{toneladas} toneladas = {kilogramos} kg")
```

**Output esperado:**
```
50 pies = 15.2400 metros
2.5 acres = 10117.15 m²
Concreto f'c = 210 kg/cm² = 20.60 MPa
5 toneladas = 5000 kg
```

---

## Paso 5: Orden de Operaciones (Prioridad)

Python sigue la **misma lógica que matemáticas:**

```
1. Paréntesis ( )
2. Potencias **
3. Multiplicación * y División /
4. Suma + y Resta -
```

**Ejemplo:**

```python
>>> 2 + 3 * 4        # primero multiplica 3*4=12, luego suma 2+12=14
14
>>> (2 + 3) * 4      # primero paréntesis 2+3=5, luego multiplica 5*4=20
20
```

**Aplicación Ingenieril:** Cálculo de carga total

```python
# Carga de un edificio:
# Peso propio de estructura: 100 ton
# Carga viva (ocupantes, muebles): 50 ton
# Carga de sismo: 30% del peso total

peso_propio = 100
carga_viva = 50
peso_total = peso_propio + carga_viva
carga_sismica = peso_total * 0.30

print(f"Peso total: {peso_total} ton")
print(f"Carga sísmica (30%): {carga_sismica} ton")
```

---

## Paso 6: El Formato Bonito - f-strings

Cuando usas `print()`, puedes hacer el resultado bonito:

**Sin formato:**
```python
>>> print(250.5)
250.5
```

**Con formato (f-string):**
```python
>>> area = 250.5
>>> print(f"El área es {area:.2f} m²")
El área es 250.50 m²
```

**Partes del f-string:**
- `f"..."` → la 'f' indica que puedes poner variables adentro
- `{variable}` → inserta el valor de la variable
- `{variable:.2f}` → muestra solo 2 decimales

### Ejercicio 4: Reporte Profesional de un Lote (10 minutos)

```python
# Datos del lote
ancho = 25.75  # metros
largo = 40.30  # metros
precio_por_m2 = 3500.00  # quetzales

# Cálculos
area = ancho * largo
precio_total = area * precio_por_m2

# Reporte bonito
print("=" * 40)
print("REPORTE DEL LOTE")
print("=" * 40)
print(f"Ancho: {ancho:.2f} m")
print(f"Largo: {largo:.2f} m")
print(f"Área: {area:.2f} m²")
print(f"Precio/m²: Q {precio_por_m2:,.2f}")
print(f"PRECIO TOTAL: Q {precio_total:,.2f}")
print("=" * 40)
```

**Output:**
```
========================================
REPORTE DEL LOTE
========================================
Ancho: 25.75 m
Largo: 40.30 m
Área: 1038.22 m²
Precio/m²: Q 3,500.00
PRECIO TOTAL: Q 3,633,785.00
========================================
```

---

## Resumen: Lo que Aprendimos Hoy

| Concepto | Ejemplo |
|---|---|
| `print()` | `print("Hola")` |
| Operaciones | `+`, `-`, `*`, `/`, `**` |
| Variables | `area = 10 * 15` |
| Formato | `f"Área: {area:.2f} m²"` |

---

## Proyecto de Hoy: "Mi Calculadora de Ingeniería"

Crea un archivo llamado `mi_primera_calculadora.py` con:

1. **3 conversiones de unidades** (ej: pies→metros, acres→m², kg/cm²→MPa)
2. **Cálculo de área y presupuesto** de un lote
3. **Un reporte formateado** que parece profesional

**Ejemplo completo:**

```python
# ===== CONVERSIONES =====
print("CONVERSIONES DE UNIDADES")
print("-" * 30)

pies = 100
metros = pies * 0.3048
print(f"{pies} pies = {metros:.4f} m")

acres = 2.5
m2 = acres * 4046.86
print(f"{acres} acres = {m2:.2f} m²")

kg_cm2 = 210
mpa = kg_cm2 * 0.0981
print(f"{kg_cm2} kg/cm² = {mpa:.2f} MPa")

# ===== PRESUPUESTO LOTE =====
print("\nPRESUPUESTO DE LOTE")
print("-" * 30)

ancho = 30.0
largo = 50.0
precio_m2 = 3500.0

area = ancho * largo
costo_total = area * precio_m2

print(f"Dimensiones: {ancho} m × {largo} m")
print(f"Área: {area:.2f} m²")
print(f"Costo/m²: Q {precio_m2:,.2f}")
print(f"COSTO TOTAL: Q {costo_total:,.2f}")
```

---

## Para la Próxima Clase

✓ Tener Python instalado y funcionando
✓ Poder ejecutar `print()` y operaciones básicas
✓ Entender cómo se usan variables y formato
✓ Prepararse para "estructuras condicionales" (if/else)

---

## Preguntas Frecuentes

**P: ¿Qué pasa si cometo un error?**
R: Python te lo dice. Si escribes `prin("Hola")` (sin 't'), Python dirá: `NameError: name 'prin' is not defined`

**P: ¿Tengo que memorizar todos los operadores?**
R: No. Son solo 6: `+`, `-`, `*`, `/`, `**`, `%`. Los usarás tanto que los memorizarás naturalmente.

**P: ¿Puedo usar Python para hacer mis tareas de cálculo?**
R: ¡SÍ! Ese es el punto. Ahorras tiempo, cometes menos errores, aprendes más.

