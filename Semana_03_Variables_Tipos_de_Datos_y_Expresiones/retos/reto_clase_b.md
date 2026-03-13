# Reto de Clase B: Calculadora de Presupuesto Rápido

## Objetivo

Crear un programa **interactivo** que:
1. Solicita dimensiones de un proyecto
2. Calcula presupuesto automáticamente
3. Muestra resultado formateado profesionalmente

---

## Especificaciones

El usuario ingresa:
- Área del lote (m²)
- Costo por m²
- Porcentaje de overhead (admin, contingencia, ganancias)

El programa calcula y muestra:
- Subtotal (área × costo/m²)
- Overhead (subtotal × %)
- **TOTAL con overhead**

---

## Código Esperado

```python
# ====================================
# CALCULADORA DE PRESUPUESTO RÁPIDO
# ====================================

print("=" * 60)
print("CALCULADORA DE PRESUPUESTO RÁPIDO")
print("=" * 60)

# Entrada de datos
print("\nIngresa los datos:")
area = float(input("  Área del proyecto (m²): "))
costo_por_m2 = float(input("  Costo por m² (Q): "))
overhead_percent = float(input("  Overhead (%) [típicamente 15-25]: "))

# Cálculos
subtotal = area * costo_por_m2
overhead = subtotal * (overhead_percent / 100)
total = subtotal + overhead

# Reporte
print("\n" + "-" * 60)
print("PRESUPUESTO")
print("-" * 60)
print(f"Área: {area:>15,.2f} m²")
print(f"Costo/m²: {costo_por_m2:>15,.2f} Q")
print(f"Subtotal: {subtotal:>15,.2f} Q")
print(f"Overhead ({overhead_percent}%): {overhead:>15,.2f} Q")
print("-" * 60)
print(f"TOTAL: {total:>15,.2f} Q")
print("-" * 60)

# Información adicional
print(f"\nCosto por m² (con overhead): Q {total/area:,.2f}/m²")

print("\n" + "=" * 60)
```

---

## Salida Esperada

```
============================================================
CALCULADORA DE PRESUPUESTO RÁPIDO
============================================================

Ingresa los datos:
  Área del proyecto (m²): 1500
  Costo por m² (Q): 2500
  Overhead (%) [típicamente 15-25]: 20

------------------------------------------------------------
PRESUPUESTO
------------------------------------------------------------
Área:                      1,500.00 m²
Costo/m²:                  2,500.00 Q
Subtotal:              3,750,000.00 Q
Overhead (20%):          750,000.00 Q
------------------------------------------------------------
TOTAL:                 4,500,000.00 Q
------------------------------------------------------------

Costo por m² (con overhead): Q 3,000.00/m²

============================================================
```

---

## Variantes (Desafíos Adicionales)

### Variante 1: Desglose detallado

```python
# Desglose en partidas (porcentajes típicos)
estructuras = subtotal * 0.35  # 35%
acabados = subtotal * 0.30     # 30%
instalaciones = subtotal * 0.20  # 20%
otros = subtotal * 0.15        # 15%

print(f"Estructuras: {estructuras:,.2f} Q")
print(f"Acabados: {acabados:,.2f} Q")
print(f"Instalaciones: {instalaciones:,.2f} Q")
```

### Variante 2: Múltiples unidades

```python
numero_unidades = int(input("¿Número de unidades? "))
costo_por_unidad = total / numero_unidades
print(f"Costo por unidad: Q {costo_por_unidad:,.2f}")
```

### Variante 3: Comparación de escenarios

```python
# Bajo
total_bajo = subtotal * (1 + 0.15)
# Medio
total_medio = subtotal * (1 + 0.20)
# Alto
total_alto = subtotal * (1 + 0.25)

print(f"Presupuesto bajo (15%): Q {total_bajo:,.2f}")
print(f"Presupuesto medio (20%): Q {total_medio:,.2f}")
print(f"Presupuesto alto (25%): Q {total_alto:,.2f}")
```

---

## Criterios de Éxito

✓ Solicita 3 datos (área, costo/m², overhead)  
✓ Realiza cálculos correctamente  
✓ Usa float para precisión  
✓ Formato profesional con líneas y alineación  
✓ f-strings con `:,.2f`  
✓ Muestra información adicional (costo/m² con overhead)  

