# Reto de Clase B: Verificador de Carga en Columna

## Objetivo

Crear un programa que:
1. **Dibuje el flowchart** de un algoritmo de verificación
2. **Escriba el pseudocódigo**
3. **Implemente en Python**

---

## Contexto Ingenieril

Un ingeniero estructural necesita verificar si una **columna de concreto** puede soportar la carga que le aplicarán.

**Datos necesarios:**
- Carga actuante (kg)
- Sección de la columna (cm²)
- Resistencia del concreto (kg/cm²)
- Factor de seguridad (1.5 típicamente)

**Fórmula de verificación:**
```
Capacidad = Resistencia × Sección × Factor de Seguridad
¿Carga Actuante <= Capacidad?
```

Si sí → PASA ✓  
Si no → FALLA ✗

---

## Paso 1: Flowchart (Dibuja esto)

```
        ┌──────────────┐
        │    INICIO    │
        └──────┬───────┘
               │
               ▼
        ┌──────────────────┐
        │ LEER:            │
        │ • Carga actuante │
        │ • Sección        │
        │ • f'c            │
        └──────┬───────────┘
               │
               ▼
        ┌──────────────────────┐
        │ Calcular capacidad:  │
        │ Cap = f'c × Sect × 1.5
        └──────┬───────────────┘
               │
               ▼
        ┌─────────────────┐
        │ ¿Carga <= Cap?  │
        └────┬────────┬──┘
             │        │
          SÍ │        │ NO
            │        │
            ▼        ▼
        ┌──────┐  ┌─────────┐
        │PASA ✓│  │FALLA ✗  │
        └──┬───┘  └────┬────┘
           │           │
           └─────┬─────┘
                 ▼
            ┌─────────┐
            │   FIN   │
            └─────────┘
```

---

## Paso 2: Pseudocódigo

```
ALGORITMO: Verificador de Columna

INICIO
  IMPRIMIR "===== VERIFICADOR DE COLUMNA ====="
  
  LEER carga_actuante    // kg
  LEER area_seccion      // cm²
  LEER f_prime           // kg/cm²
  
  DEFINIR factor_seguridad = 1.5
  
  // Cálculo
  capacidad = f_prime * area_seccion * factor_seguridad
  
  // Verificación
  IMPRIMIR "Carga actuante: " + carga_actuante + " kg"
  IMPRIMIR "Capacidad: " + capacidad + " kg"
  
  SI carga_actuante <= capacidad ENTONCES
    IMPRIMIR "RESULTADO: PASA ✓"
    margen = capacidad - carga_actuante
    IMPRIMIR "Margen de seguridad: " + margen + " kg"
  SINO
    IMPRIMIR "RESULTADO: FALLA ✗"
    deficit = carga_actuante - capacidad
    IMPRIMIR "Déficit: " + deficit + " kg"
  FIN SI
  
FIN
```

---

## Paso 3: Código Python

```python
# ====================================================
# VERIFICADOR DE COLUMNA DE CONCRETO
# ====================================================

print("=" * 60)
print("VERIFICADOR DE COLUMNA DE CONCRETO")
print("=" * 60)

# Entrada de datos
print("\nIngresa los datos de la columna:")
carga_actuante = float(input("Carga actuante (kg): "))
area_seccion = float(input("Área de sección (cm²): "))
f_prime = float(input("f'c del concreto (kg/cm²): "))

# Definir factor de seguridad
factor_seguridad = 1.5

# Cálculo
capacidad = f_prime * area_seccion * factor_seguridad

# Mostrar datos
print("\n" + "-" * 60)
print("VERIFICACIÓN")
print("-" * 60)
print(f"Carga actuante: {carga_actuante:,.0f} kg")
print(f"Área de sección: {area_seccion:,.2f} cm²")
print(f"f'c: {f_prime} kg/cm²")
print(f"Factor de seguridad: {factor_seguridad}")
print(f"Capacidad: {capacidad:,.0f} kg")

# Decisión
print("\n" + "-" * 60)
if carga_actuante <= capacidad:
    print("RESULTADO: PASA ✓")
    margen = capacidad - carga_actuante
    porcentaje_margen = (margen / capacidad) * 100
    print(f"Margen de seguridad: {margen:,.0f} kg ({porcentaje_margen:.1f}%)")
else:
    print("RESULTADO: FALLA ✗")
    deficit = carga_actuante - capacidad
    porcentaje_deficit = (deficit / carga_actuante) * 100
    print(f"Déficit de capacidad: {deficit:,.0f} kg ({porcentaje_deficit:.1f}%)")
    print("⚠️ RECOMENDACIÓN: Aumentar sección o usar concreto de mayor resistencia")

print("-" * 60)

```

---

## Salida Esperada (Escenario 1: PASA)

```
============================================================
VERIFICADOR DE COLUMNA DE CONCRETO
============================================================

Ingresa los datos de la columna:
Carga actuante (kg): 50000
Área de sección (cm²): 400
f'c del concreto (kg/cm²): 210

------------------------------------------------------------
VERIFICACIÓN
------------------------------------------------------------
Carga actuante: 50,000 kg
Área de sección: 400.00 cm²
f'c: 210 kg/cm²
Factor de seguridad: 1.5
Capacidad: 126,000 kg

------------------------------------------------------------
RESULTADO: PASA ✓
Margen de seguridad: 76,000 kg (60.3%)
------------------------------------------------------------
```

---

## Salida Esperada (Escenario 2: FALLA)

```
============================================================
VERIFICADOR DE COLUMNA DE CONCRETO
============================================================

Ingresa los datos de la columna:
Carga actuante (kg): 100000
Área de sección (cm²): 300
f'c del concreto (kg/cm²): 210

------------------------------------------------------------
VERIFICACIÓN
------------------------------------------------------------
Carga actuante: 100,000 kg
Área de sección: 300.00 cm²
f'c: 210 kg/cm²
Factor de seguridad: 1.5
Capacidad: 94,500 kg

------------------------------------------------------------
RESULTADO: FALLA ✗
Déficit de capacidad: 5,500 kg (5.5%)
⚠️ RECOMENDACIÓN: Aumentar sección o usar concreto de mayor resistencia
------------------------------------------------------------
```

---

## Variantes (Desafíos Adicionales)

### Variante 1: Sugerir nueva sección

```python
if carga_actuante > capacidad:
    print("Calculando sección mínima necesaria...")
    area_minima = carga_actuante / (f_prime * factor_seguridad)
    print(f"Área mínima recomendada: {area_minima:.2f} cm²")
```

### Variante 2: Comparar dos opciones

```python
# Opción A: Aumentar sección
# Opción B: Aumentar f'c
```

### Variante 3: Múltiples columnas

```python
# Leer N columnas y verificar cada una
```

---

## Criterios de Éxito

✓ Flowchart está dibujado (papel o digital)  
✓ Pseudocódigo está estructurado  
✓ Código Python corre sin errores  
✓ Verifica correctamente (PASA/FALLA)  
✓ Muestra margen o déficit  
✓ Formatos bonitos con líneas separadoras  

