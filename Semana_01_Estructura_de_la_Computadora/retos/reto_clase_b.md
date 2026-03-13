# Reto de Clase B: Mi Primera Calculadora de Ingeniería

## Objetivo

Escribir un programa Python que **convierta 5 medidas comunes** en Guatemala de unidades imperiales a métricas, con **formato profesional**.

---

## Contexto

En Guatemala, muchos materiales de construcción importados vienen en **pies** (feet) o **acres**, pero los planos están en **metros** y **m²**. Tu calculadora debe convertir rápidamente.

---

## Conversiones a Implementar

| De | A | Factor |
|---|---|---|
| Pies (ft) | Metros (m) | × 0.3048 |
| Pulgadas (in) | Centímetros (cm) | × 2.54 |
| Acres | Metros cuadrados (m²) | × 4046.86 |
| Millas | Kilómetros (km) | × 1.609 |
| Kilogramos/cm² | MPa | × 0.0981 |

---

## Código Esperado

```python
# =====================================
# CONVERTIDOR DE UNIDADES
# Para Ingeniería Civil en Guatemala
# =====================================

print("CONVERSIÓN DE MEDIDAS COMUNES")
print("=" * 50)

# 1. Pies a metros
print("\n1. LONGITUD: Pies a Metros")
print("-" * 50)
pies = 100
metros = pies * 0.3048
print(f"   {pies} pies = {metros:.4f} metros")

# 2. Pulgadas a centímetros
print("\n2. LONGITUD PEQUEÑA: Pulgadas a Centímetros")
print("-" * 50)
pulgadas = 12
centimetros = pulgadas * 2.54
print(f"   {pulgadas} pulgadas = {centimetros:.2f} cm")

# 3. Acres a metros cuadrados
print("\n3. ÁREA: Acres a Metros Cuadrados")
print("-" * 50)
acres = 2.5
metros_cuadrados = acres * 4046.86
print(f"   {acres} acres = {metros_cuadrados:,.2f} m²")

# 4. Millas a kilómetros
print("\n4. DISTANCIA: Millas a Kilómetros")
print("-" * 50)
millas = 5
kilometros = millas * 1.609
print(f"   {millas} millas = {kilometros:.2f} km")

# 5. kg/cm² a MPa (resistencia del concreto)
print("\n5. RESISTENCIA: kg/cm² a MPa")
print("-" * 50)
resistencia_kg_cm2 = 210  # Norma mínima en Guatemala
resistencia_mpa = resistencia_kg_cm2 * 0.0981
print(f"   Concreto f'c = {resistencia_kg_cm2} kg/cm²")
print(f"              = {resistencia_mpa:.2f} MPa")

print("\n" + "=" * 50)
print("Fin del convertidor")
```

---

## Output Esperado

```
==================================================
CONVERSIÓN DE MEDIDAS COMUNES
==================================================

1. LONGITUD: Pies a Metros
--------------------------------------------------
   100 pies = 30.4800 metros

2. LONGITUD PEQUEÑA: Pulgadas a Centímetros
--------------------------------------------------
   12 pulgadas = 30.48 cm

3. ÁREA: Acres a Metros Cuadrados
--------------------------------------------------
   2.5 acres = 10,117.15 m²

4. DISTANCIA: Millas a Kilómetros
--------------------------------------------------
   5 millas = 8.05 km

5. RESISTENCIA: kg/cm² a MPa
--------------------------------------------------
   Concreto f'c = 210 kg/cm²
              = 20.60 MPa

==================================================
Fin del convertidor
```

---

## Variantes (Si Tienes Tiempo)

### Variante 1: Convertidor con input()

```python
# Usuario ingresa el valor a convertir
valor_pies = float(input("¿Cuántos pies? "))
valor_metros = valor_pies * 0.3048
print(f"{valor_pies} pies = {valor_metros:.4f} metros")
```

### Variante 2: Tabla de Conversión

```python
# Convertir múltiples valores de pies a metros
print("TABLA DE CONVERSIÓN: Pies a Metros")
print("-" * 30)
print(f"{'Pies':<10} | {'Metros':<10}")
print("-" * 30)

for pies in [10, 20, 30, 50, 100]:
    metros = pies * 0.3048
    print(f"{pies:<10} | {metros:<10.4f}")
```

**Output:**
```
TABLA DE CONVERSIÓN: Pies a Metros
------------------------------
Pies       | Metros
------------------------------
10         | 3.0480
20         | 6.0960
30         | 9.1440
50         | 15.2400
100        | 30.4800
```

---

## Pasos para Completar el Reto

1. **Abre un editor** (VS Code, Thonny, o bloc de notas)
2. **Copia el código** de arriba
3. **Cambia los valores** (experimenta con diferentes números)
4. **Agrega dos conversiones más** (elige de la tabla de factores)
5. **Guarda como:** `mi_calculadora_ingenieria.py`
6. **Corre el programa:** `python mi_calculadora_ingenieria.py`

---

## Preguntas de Reflexión

1. ¿Cuántos segundos tardó en correr tu programa?
2. ¿Cuántos minutos habría tardado con calculadora?
3. ¿Qué pasaría si necesitaras convertir 100 valores diferentes?
4. ¿Cómo harías para que el programa pida el valor al usuario (usando `input()`)?

---

## Criterios de Éxito

✓ El programa corre sin errores  
✓ Muestra al menos 5 conversiones  
✓ Usa `print()` con formato bonito (f-strings)  
✓ Usa líneas separadoras (`---`, `===`) para hacerlo profesional  
✓ Los valores convertidos son correctos matemáticamente  

