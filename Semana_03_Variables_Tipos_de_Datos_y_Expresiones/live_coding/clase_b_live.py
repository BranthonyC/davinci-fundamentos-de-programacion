# ====================================================================
# CLASE EN VIVO - Semana 3, Clase B
# Tema: Expresiones Matemáticas Avanzadas
# Duración: 50 minutos
# Herramienta recomendada: Thonny + Python Tutor
# ====================================================================

print("=" * 70)
print("EXPRESIONES MATEMÁTICAS - CALCULADORA DE NOTAS")
print("=" * 70 + "\n")

print("Objetivo: Calcular la nota final de un estudiante")
print("Sistema: 40% asignaciones + 30% parcial + 30% final\n")

# === PASO 1: Ejemplo con valores fijos ===

asignaciones = 85
parcial = 78
final = 82

print("=" * 70)
print("EJEMPLO 1: CÁLCULO CON VALORES FIJOS")
print("=" * 70)

print(f"\nNotas del estudiante:")
print(f"  Asignaciones: {asignaciones}")
print(f"  Parcial: {parcial}")
print(f"  Final: {final}")

nota_final = (asignaciones * 0.4) + (parcial * 0.3) + (final * 0.3)

print(f"\nCálculo paso a paso:")
print(f"  (85 × 0.4) + (78 × 0.3) + (82 × 0.3)")
print(f"  = {asignaciones * 0.4} + {parcial * 0.3} + {final * 0.3}")
print(f"  = {nota_final}")

print(f"\nNota final redondeada: {round(nota_final, 2)}")

# === PASO 2: Desglose del cálculo ===

print("\n" + "=" * 70)
print("DESGLOSE DETALLADO")
print("=" * 70)

contribucion_asignaciones = asignaciones * 0.4
contribucion_parcial = parcial * 0.3
contribucion_final = final * 0.3

print(f"\nContribuciones:")
print(f"  Asignaciones: {asignaciones} × 0.40 = {contribucion_asignaciones}")
print(f"  Parcial:      {parcial} × 0.30 = {contribucion_parcial}")
print(f"  Final:        {final} × 0.30 = {contribucion_final}")
print(f"  Total:        {nota_final:.2f}")

# === PASO 3: Clasificación ===

print("\n" + "=" * 70)
print("CLASIFICACIÓN")
print("=" * 70)

if nota_final >= 90:
    categoria = "A (Excelente)"
elif nota_final >= 80:
    categoria = "B (Bueno)"
elif nota_final >= 70:
    categoria = "C (Satisfactorio)"
elif nota_final >= 60:
    categoria = "D (Aceptable)"
else:
    categoria = "F (Insuficiente)"

print(f"Nota {nota_final:.2f} = {categoria}")

# === PASO 4: Pedir entrada del usuario ===

print("\n\n" + "=" * 70)
print("EJEMPLO 2: CÁLCULO CON ENTRADA DEL USUARIO")
print("=" * 70 + "\n")

nombre = input("¿Nombre del estudiante? ")

print(f"\nIngresa las calificaciones para {nombre}:")
asig_texto = input("  Asignaciones (0-100): ")
parc_texto = input("  Parcial (0-100): ")
final_texto = input("  Final (0-100): ")

asig = float(asig_texto)
parc = float(parc_texto)
final_num = float(final_texto)

nota = (asig * 0.4) + (parc * 0.3) + (final_num * 0.3)

print(f"\n{nombre}:")
print(f"  Asignaciones: {asig} → contribuye {asig * 0.4:.2f}")
print(f"  Parcial: {parc} → contribuye {parc * 0.3:.2f}")
print(f"  Final: {final_num} → contribuye {final_num * 0.3:.2f}")
print(f"  Nota final: {nota:.2f}")

if nota >= 60:
    print(f"  Estado: APROBADO")
else:
    print(f"  Estado: REPROBADO (falta {60 - nota:.2f} puntos)")

# === PASO 5: Función reutilizable ===

print("\n\n" + "=" * 70)
print("FUNCIÓN REUTILIZABLE")
print("=" * 70 + "\n")

def calcular_nota_final(asignaciones, parcial, final):
    return (asignaciones * 0.4) + (parcial * 0.3) + (final * 0.3)

# Probar con varios estudiantes
estudiantes = [
    ("María", 90, 85, 88),
    ("Juan", 75, 70, 72),
    ("Pedro", 55, 50, 48),
]

print("Resultados:")
for est_nombre, asig, parc, final in estudiantes:
    nota = calcular_nota_final(asig, parc, final)
    estado = "APROBADO" if nota >= 60 else "REPROBADO"
    print(f"  {est_nombre}: {nota:.2f} - {estado}")

print("\n" + "=" * 70)

