# Reto Clase B - Calculadora de Notas

## Tiempo estimado: 30 minutos
## Herramienta recomendada: Thonny, Python Tutor

## Descripción

En muchas universidades, la calificación final se calcula como:
- 40% asignaciones
- 30% examen parcial
- 30% examen final

En este reto, vamos a crear un programa que calcule la nota final automáticamente. Aprenderemos:
- Uso de variables numéricas (INT y FLOAT)
- Operaciones matemáticas (suma, multiplicación, división)
- Uso de nombres de variables descriptivos
- Verificación de resultados

## Guión para el Profesor (Live Coding)

### Paso 1: Explicar la fórmula de cálculo
"La nota final = (asignaciones × 0.4) + (parcial × 0.3) + (final × 0.3)"

### Paso 2: Pedir las tres notas del usuario
"Vamos a pedir: nota de asignaciones, nota del parcial, nota del final"

### Paso 3: Hacer los cálculos
"Multiplicamos cada nota por su peso, sumamos, y obtenemos la nota final"

### Paso 4: Mostrar detalles del cálculo
"Mostramos cada componente del cálculo de forma clara"

### Paso 5: Determinar si pasó o no
"Si la nota final es >= 60, pasó. Si no, perdió"

### Paso 6: Hacer código reutilizable
"Crear una función que pueda usarse para cualquier estudiante"

## Código Inicio (escribir esto primero en vivo)

```python
# CLASE EN VIVO - Semana 3, Clase B
# Tema: Expresiones Matemáticas - Calculadora de Notas
# Herramienta: Thonny

print("=" * 60)
print("CALCULADORA DE NOTAS FINALES")
print("=" * 60 + "\n")

# Pedir notas
asignaciones = float(input("Nota de asignaciones (0-100): "))
parcial = float(input("Nota de examen parcial (0-100): "))
final = float(input("Nota de examen final (0-100): "))

# Calcular nota final
nota_final = (asignaciones * 0.4) + (parcial * 0.3) + (final * 0.3)

print(f"\nNota final: {nota_final}")
```

## Solución Esperada

```python
# CLASE EN VIVO - Semana 3, Clase B
# Tema: Expresiones Matemáticas y Tipos de Datos
# Herramienta: Thonny

print("=" * 70)
print("CALCULADORA DE CALIFICACIÓN FINAL")
print("=" * 70 + "\n")

print("Sistema de calificación:")
print("  - Asignaciones: 40%")
print("  - Examen Parcial: 30%")
print("  - Examen Final: 30%")
print("  - Total: 100%\n")

# === PASO 1: Pedir datos del estudiante ===

nombre_estudiante = input("¿Nombre del estudiante? ")
carnet = input("¿Número de carnet? ")

# === PASO 2: Pedir las tres notas ===

print("\nIngresa las calificaciones (0-100):")

# Asignaciones (40%)
nota_asignaciones_texto = input("  Nota de asignaciones: ")
nota_asignaciones = float(nota_asignaciones_texto)

# Examen Parcial (30%)
nota_parcial_texto = input("  Nota de examen parcial: ")
nota_parcial = float(nota_parcial_texto)

# Examen Final (30%)
nota_final_texto = input("  Nota de examen final: ")
nota_final_examen = float(nota_final_texto)

# === PASO 3: Calcular la nota final ===

# Fórmula: (asignaciones × 0.4) + (parcial × 0.3) + (final × 0.3)

contribucion_asignaciones = nota_asignaciones * 0.4
contribucion_parcial = nota_parcial * 0.3
contribucion_final = nota_final_examen * 0.3

nota_final_total = contribucion_asignaciones + contribucion_parcial + contribucion_final

# === PASO 4: Mostrar detalles del cálculo ===

print("\n" + "=" * 70)
print("DETALLES DEL CÁLCULO")
print("=" * 70)

print(f"\nEstudiante: {nombre_estudiante}")
print(f"Carnet: {carnet}")

print(f"\nCálculo:")
print(f"  Asignaciones: {nota_asignaciones} × 0.40 = {contribucion_asignaciones:.2f}")
print(f"  Parcial:      {nota_parcial} × 0.30 = {contribucion_parcial:.2f}")
print(f"  Final:        {nota_final_examen} × 0.30 = {contribucion_final:.2f}")
print(f"  " + "-" * 40)
print(f"  TOTAL:        {nota_final_total:.2f}")

# === PASO 5: Redondear y mostrar resultado final ===

nota_redondeada = round(nota_final_total, 2)

print(f"\nNota Final (redondeada): {nota_redondeada}")

# === PASO 6: Determinar aprobación ===

nota_minima = 60  # En muchas universidades 60 es la nota mínima

aprobado = nota_final_total >= nota_minima

print(f"\nNota mínima para pasar: {nota_minima}")

if aprobado:
    print(f"Estado: ✓ APROBADO")
    diferencia = nota_final_total - nota_minima
    print(f"Margen: {diferencia:.2f} puntos arriba del mínimo")
else:
    print(f"Estado: ✗ REPROBADO")
    diferencia = nota_minima - nota_final_total
    print(f"Falta: {diferencia:.2f} puntos para pasar")

# === PASO 7: Clasificar en categorías ===

print("\n" + "-" * 70)
print("CLASIFICACIÓN:")

if nota_final_total >= 90:
    categoria = "A (Excelente)"
elif nota_final_total >= 80:
    categoria = "B (Bueno)"
elif nota_final_total >= 70:
    categoria = "C (Satisfactorio)"
elif nota_final_total >= 60:
    categoria = "D (Aceptable)"
else:
    categoria = "F (Insuficiente)"

print(f"Categoría: {categoria}")

# === PASO 8: Análisis de qué componente fue más bajo ===

print("\n" + "-" * 70)
print("ANÁLISIS:")

notas = {
    "Asignaciones": nota_asignaciones,
    "Parcial": nota_parcial,
    "Final": nota_final_examen
}

nota_mas_baja = min(notas.values())
componente_bajo = [k for k, v in notas.items() if v == nota_mas_baja][0]

print(f"Componente más bajo: {componente_bajo} ({nota_mas_baja})")

nota_mas_alta = max(notas.values())
componente_alto = [k for k, v in notas.items() if v == nota_mas_alta][0]

print(f"Componente más alto: {componente_alto} ({nota_mas_alta})")

# === PASO 9: Recomendaciones ===

print("\n" + "-" * 70)
print("RECOMENDACIONES:")

if not aprobado:
    print("Necesitas repasar los temas del curso.")
    print(f"Te falta {diferencia:.2f} puntos para pasar.")
    print(f"Considera tomar tutorías o estudiar más para mejorar.")
elif nota_final_total < 70:
    print("Pasaste, pero considera mejorar tu estudio.")
    print(f"Podrías alcanzar una categoría más alta con más esfuerzo.")
else:
    print("¡Excelente desempeño! Continúa así.")

# === PASO 10: Función reutilizable ===

print("\n\n" + "=" * 70)
print("FUNCIÓN PARA CALCULAR CUALQUIER ESTUDIANTE")
print("=" * 70 + "\n")

def calcular_nota_final(asignaciones, parcial, final):
    """
    Calcula la nota final de un estudiante.
    
    Parámetros:
      asignaciones: nota de asignaciones (0-100)
      parcial: nota de parcial (0-100)
      final: nota de final (0-100)
    
    Retorna:
      diccionario con nota final y estado
    """
    
    nota_total = (asignaciones * 0.4) + (parcial * 0.3) + (final * 0.3)
    aprobado = nota_total >= 60
    
    return {
        "nota_final": round(nota_total, 2),
        "aprobado": aprobado,
        "categoría": "A" if nota_total >= 90 else "B" if nota_total >= 80 else "C" if nota_total >= 70 else "D" if nota_total >= 60 else "F"
    }

# Probar la función
print("Probando función con otros estudiantes:\n")

estudiantes = [
    ("María", 85, 78, 82),
    ("Juan", 92, 88, 95),
    ("Pedro", 55, 50, 48),
]

for nombre, asig, parc, final in estudiantes:
    resultado = calcular_nota_final(asig, parc, final)
    estado = "APROBADO" if resultado["aprobado"] else "REPROBADO"
    print(f"{nombre}: {resultado['nota_final']} - {estado} (Categoría {resultado['categoría']})")

print("\n" + "=" * 70)
```

## Preguntas para la Clase

1. **¿Por qué multiplicamos por 0.4, 0.3 y 0.3 en lugar de por 40, 30 y 30?**
   - Respuesta esperada: Porque los porcentajes son fracciones. 40% = 40/100 = 0.4. Multiplicar por 0.4 es lo correcto.

2. **¿Qué significa round(número, 2)?**
   - Respuesta esperada: Redondea el número a 2 decimales. round(92.456, 2) = 92.46.

3. **¿Qué hubiera pasado si la fórmula fuera (asignaciones + parcial + final) / 3?**
   - Respuesta esperada: Sería un promedio simple, sin pesos. Pero eso no es correcto según el sistema de calificación.

4. **¿Cómo verificas que tu fórmula es correcta?**
   - Respuesta esperada: Si todas las notas fueran 80, la nota final debería ser 80. (80×0.4) + (80×0.3) + (80×0.3) = 32 + 24 + 24 = 80. Correcto.

5. **¿Cuál es el peor escenario? (Cuándo repruebas de todas formas)**
   - Respuesta esperada: Cuando todas tus notas son menores a 60. O cuando el promedio ponderado es menor a 60.

## Variación Avanzada (si hay tiempo)

```python
# Crear múltiples estudiantes y ordenarlos

class Estudiante:
    def __init__(self, nombre, asignaciones, parcial, final):
        self.nombre = nombre
        self.asignaciones = asignaciones
        self.parcial = parcial
        self.final = final
        self.nota_final = (asignaciones * 0.4) + (parcial * 0.3) + (final * 0.3)
    
    def __repr__(self):
        return f"{self.nombre}: {self.nota_final:.2f}"

# Crear lista de estudiantes
estudiantes = [
    Estudiante("María", 85, 78, 82),
    Estudiante("Juan", 92, 88, 95),
    Estudiante("Pedro", 55, 50, 48),
    Estudiante("Ana", 78, 82, 85),
]

# Ordenar por nota
estudiantes_ordenados = sorted(estudiantes, key=lambda e: e.nota_final, reverse=True)

print("RANKING DE ESTUDIANTES:")
for i, est in enumerate(estudiantes_ordenados, 1):
    print(f"{i}. {est}")
```

