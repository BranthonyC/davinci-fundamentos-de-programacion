# Diapositivas: Tu Primera Herramienta - Python

---

## Diapositiva 1: Python en Tu Máquina

### ¿Dónde está Python?

```
Windows / Mac / Linux
      ↓
   Símbolo del sistema / Terminal
      ↓
   python --version
      ↓
   Python 3.10.x ✓ (ya está)
```

Si no lo ves: descarga en www.python.org (es gratis)

---

## Diapositiva 2: Tres Formas de Usar Python

```
1. INTERACTIVO           2. ARCHIVO .py          3. IDE
   (rápido, probar)       (profesional, guardar) (visual, fácil)
   
   >>> print("Hola")      mi_programa.py          Thonny
   Hola                   [código guardado]       [click aquí]
   
   Para aprender          Para proyectos          Para principiantes
```

**Hoy:** Modo interactivo → Archivos .py

---

## Diapositiva 3: Tu Primera Línea de Código

### `print()` = muestra en pantalla

```python
>>> print("Hola, Ingeniero Civil")
Hola, Ingeniero Civil
```

| Código | Resultado |
|---|---|
| `print(10)` | 10 |
| `print(10 + 5)` | 15 |
| `print("Área")` | Área |

---

## Diapositiva 4: Python como Calculadora

### Operaciones básicas:

```
+   Suma           10 + 5 = 15
-   Resta          10 - 5 = 5
*   Multiplicación 10 * 5 = 50
/   División       10 / 5 = 2.0
**  Potencia       2 ** 3 = 8
%   Módulo         10 % 3 = 1
```

**Aplicación:** Cálculo de área de un lote

```python
>>> 10 * 15
150
```

---

## Diapositiva 5: Variables = Cajas Etiquetadas

```
Sin Python (Excel):
┌────────────┐
│   Cell A1  │ = 10
└────────────┘

Con Python:
ancho = 10
largo = 15
area = ancho * largo  # 150
```

**Ventaja:** El nombre `area` describe qué es (vs "A1")

---

## Diapositiva 6: Conversión de Unidades

### Problema real en Guatemala

```
Material en pies (ft) → necesito metros (m)
1 pie = 0.3048 metros

100 ft = 100 * 0.3048 = 30.48 m

Con Python:
pies = 100
metros = pies * 0.3048
print(f"{pies} ft = {metros:.4f} m")
```

| De | A | Convertir |
|---|---|---|
| Pies | Metros | × 0.3048 |
| Acres | m² | × 4046.86 |
| kg/cm² | MPa | × 0.0981 |

---

## Diapositiva 7: Orden de Operaciones

### Python respeta la matemática

```
1. Paréntesis ( )
2. Potencias **
3. * y /
4. + y -
```

**Ejemplo:**

```python
2 + 3 * 4 = ?

Paso 1: 3 * 4 = 12
Paso 2: 2 + 12 = 14
```

**Aplicación:** Cálculo de carga sísmica

```python
peso = 100
carga_sismica = peso * 0.30
```

---

## Diapositiva 8: Formato Bonito (f-strings)

### De aquí:
```python
area = 250.5
print(area)
# Output: 250.5
```

### A aquí:
```python
print(f"Área: {area:.2f} m²")
# Output: Área: 250.50 m²
```

**Esto es un REPORTE profesional, no solo números.**

