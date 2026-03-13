# Reto de Clase A: Ficha Técnica del Proyecto

## Objetivo

Crear un programa que **recopile datos de un proyecto** usando variables de diferentes tipos, realice cálculos y muestre un reporte profesional.

---

## Datos a Recopilar

Tu programa debe almacenar:

| Dato | Tipo | Ejemplo |
|---|---|---|
| Nombre del proyecto | str | "Condominio Laureles" |
| Ubicación | str | "Zona 10, Guatemala" |
| Número de pisos | int | 12 |
| Área de planta típica | float | 250.5 (m²) |
| Costo por m² | float | 3500.0 (Q) |
| Cumple norma | bool | True |

---

## Código Esperado

```python
# ====================================
# FICHA TÉCNICA DEL PROYECTO
# ====================================

# Entrada de datos
print("Ingresa los datos del proyecto:")
proyecto = input("  Nombre: ")
ubicacion = input("  Ubicación: ")
pisos = int(input("  Número de pisos: "))
area_planta = float(input("  Área de planta (m²): "))
costo_m2 = float(input("  Costo por m² (Q): "))
cumple_norma_input = input("  ¿Cumple norma? (sí/no): ")
cumple_norma = cumple_norma_input.lower() == "sí"

# Cálculos
area_total = area_planta * pisos
costo_total = area_total * costo_m2

# Reporte
print("\n" + "=" * 60)
print("FICHA TÉCNICA DEL PROYECTO")
print("=" * 60)
print(f"\nProyecto: {proyecto}")
print(f"Ubicación: {ubicacion}")
print(f"\nESPECIFICACIONES TÉCNICAS:")
print(f"  • Pisos: {pisos}")
print(f"  • Área por planta: {area_planta:.2f} m²")
print(f"  • Área total: {area_total:.2f} m²")
print(f"  • Cumple norma: {cumple_norma}")

print(f"\nPRESUPUESTO:")
print(f"  • Costo por m²: Q {costo_m2:,.2f}")
print(f"  • COSTO TOTAL: Q {costo_total:,.2f}")

print("\n" + "=" * 60)
```

---

## Salida Esperada

```
Ingresa los datos del proyecto:
  Nombre: Condominio Laureles
  Ubicación: Zona 10, Guatemala
  Número de pisos: 12
  Área de planta (m²): 250.5
  Costo por m² (Q): 3500
  ¿Cumple norma? (sí/no): sí

============================================================
FICHA TÉCNICA DEL PROYECTO
============================================================

Proyecto: Condominio Laureles
Ubicación: Zona 10, Guatemala

ESPECIFICACIONES TÉCNICAS:
  • Pisos: 12
  • Área por planta: 250.50 m²
  • Área total: 3006.00 m²
  • Cumple norma: True

PRESUPUESTO:
  • Costo por m²: Q 3,500.00
  • COSTO TOTAL: Q 10,521,000.00

============================================================
```

---

## Variantes (Desafíos Adicionales)

### Variante 1: Agregar más cálculos

```python
# Costo de mano de obra
costo_mano_obra = area_total * 150  # Q 150 por m²

# Costo de materiales
porcentaje_materiales = 0.60  # 60% del total
costo_materiales = costo_total * porcentaje_materiales

# Costo de administración
costo_admin = costo_total * 0.10  # 10%
```

### Variante 2: Conversión de unidades

```python
area_acres = area_total / 4046.86
print(f"Área en acres: {area_acres:.4f}")
```

### Variante 3: Información adicional

```python
# Calcular número de unidades (por piso)
unidades_por_piso = int(input("  Unidades por piso: "))
total_unidades = unidades_por_piso * pisos
costo_por_unidad = costo_total / total_unidades

print(f"  • Total de unidades: {total_unidades}")
print(f"  • Costo por unidad: Q {costo_por_unidad:,.2f}")
```

---

## Criterios de Éxito

✓ El programa solicita 6 datos diferentes  
✓ Usa variables de 4 tipos diferentes (int, float, str, bool)  
✓ Realiza cálculos: área total, costo total  
✓ Muestra un reporte profesional formateado  
✓ Usa f-strings con formato `:,.2f`  
✓ Incluye líneas separadoras para claridad  

