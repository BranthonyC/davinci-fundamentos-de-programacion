"""
CALCULADORA DE SALARIO CON IMPUESTOS
=====================================
Programa que calcula el salario neto de un trabajador en Guatemala,
considerando descuentos por IGSS (Instituto Guatemalteco de Seguridad Social)
e ISR (Impuesto sobre la Renta).

Contexto: Guatemala
- IGSS: 3.67% del salario bruto
- ISR: Impuesto progresivo según tramos de ingreso

Autor: Curso de Fundamentos de Programación
Propósito: Demostrar cálculos secuenciales con datos del mundo real
"""

print("=" * 70)
print("CALCULADORA DE SALARIO - REPÚBLICA DE GUATEMALA")
print("=" * 70)

# ============================================================================
# ENTRADA: Solicitar datos del empleado
# ============================================================================

print("\n--- INFORMACIÓN DEL EMPLEADO ---")

# Nombre del empleado
nombre = input("Nombre del empleado: ")

# Salario bruto mensual
salario_bruto = float(input("Salario bruto mensual (en Q): "))

# ============================================================================
# PROCESAMIENTO: Calcular descuentos e impuestos
# ============================================================================

print("\n--- CÁLCULO DE DESCUENTOS ---")

# DESCUENTO IGSS: 3.67% del salario bruto
# IGSS es obligatorio para todos los trabajadores
tasa_igss = 0.0367
descuento_igss = salario_bruto * tasa_igss

# CÁLCULO DE ISR (Impuesto sobre la Renta)
# Sistema de tramos progresivos en Guatemala (2024)
# Tramo 1: 0 a 27,625.00 Q → 0% (exento)
# Tramo 2: 27,625.00 a 34,495.00 Q → 5%
# Tramo 3: 34,495.00 a 41,365.00 Q → 10%
# Tramo 4: Arriba de 41,365.00 Q → 20%

# Para simplificar, usamos una tasa aproximada
# ISR se calcula sobre (salario - IGSS)
salario_base_isr = salario_bruto - descuento_igss

# Determinación de tasa ISR según salario
if salario_base_isr <= 27625:
    tasa_isr = 0.00
    tramo_isr = "Tramo 1 (Exento)"
elif salario_base_isr <= 34495:
    tasa_isr = 0.05
    tramo_isr = "Tramo 2 (5%)"
elif salario_base_isr <= 41365:
    tasa_isr = 0.10
    tramo_isr = "Tramo 3 (10%)"
else:
    tasa_isr = 0.20
    tramo_isr = "Tramo 4 (20%)"

# Cálculo del ISR
descuento_isr = salario_base_isr * tasa_isr

# Total de descuentos
total_descuentos = descuento_igss + descuento_isr

# Salario neto (lo que realmente recibe)
salario_neto = salario_bruto - total_descuentos

# ============================================================================
# SALIDA: Mostrar resultados
# ============================================================================

print("\n" + "=" * 70)
print(f"RECIBO DE SALARIO - {nombre.upper()}")
print("=" * 70)

# Encabezado
print(f"\nEmpleado: {nombre}")
print(f"Período: Mensual")
print(f"Fecha: {__import__('datetime').datetime.now().strftime('%d/%m/%Y')}")

# Detalles de ingresos
print("\n--- INGRESOS ---")
print(f"Salario Bruto:          Q{salario_bruto:>12,.2f}")

# Detalles de descuentos
print("\n--- DESCUENTOS ---")
print(f"IGSS (3.67%):           Q{descuento_igss:>12,.2f}")
print(f"ISR ({tramo_isr}):         Q{descuento_isr:>12,.2f}")
print(f"{'─' * 70}")
print(f"Total Descuentos:       Q{total_descuentos:>12,.2f}")

# Resultado final
print("\n--- RESUMEN FINAL ---")
print(f"Salario Bruto:          Q{salario_bruto:>12,.2f}")
print(f"Menos Descuentos:       Q{total_descuentos:>12,.2f}")
print(f"{'═' * 70}")
print(f"SALARIO NETO:           Q{salario_neto:>12,.2f}")
print(f"{'═' * 70}")

# Información adicional
porcentaje_descuento = (total_descuentos / salario_bruto) * 100
print(f"\nPorcentaje de descuento: {porcentaje_descuento:.2f}%")
print(f"Retención neta por hora: Q{salario_neto / 160:>12,.2f} (aprox. 160 hrs/mes)")

# ============================================================================
# NOTA IMPORTANTE
# ============================================================================

print("\n" + "=" * 70)
print("NOTA: Este cálculo es aproximado con fines educativos.")
print("Consulta con contabilidad para cálculos oficiales.")
print("=" * 70)
