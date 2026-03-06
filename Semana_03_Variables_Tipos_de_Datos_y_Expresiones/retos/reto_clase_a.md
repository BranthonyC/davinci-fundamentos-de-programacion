# Reto Clase A - El Perfil del Estudiante

## Tiempo estimado: 25 minutos
## Herramienta recomendada: Thonny (ver tipos de datos en panel de variables)

## Descripción

Vamos a crear un programa que recopila información de estudiantes usando diferentes TIPOS DE DATOS. Aprenderemos que Python tiene tipos específicos para diferentes tipos de información: strings para nombres, integers para edades, floats para calificaciones, booleans para sí/no.

Este es el primer reto donde aplicaremos TODOS los tipos de datos que hemos aprendido.

## Guión para el Profesor (Live Coding)

### Paso 1: Mostrar los tipos de datos que vamos a usar
"Hoy usaremos: str (texto), int (números enteros), float (números decimales), bool (verdadero/falso)"

### Paso 2: Crear variables para un estudiante ejemplo
"Voy a crear las variables para un estudiante de ejemplo"

### Paso 3: Mostrar el tipo de cada variable con type()
"Miren, Python sabe qué tipo es cada variable. Vamos a verificar"

### Paso 4: Pedir datos al usuario (conversión de tipos)
"Ahora preguntaré a un estudiante real sus datos. Recuerden que input() siempre retorna texto"

### Paso 5: Mostrar el perfil completo
"Estos son todos los datos recopilados y sus tipos"

### Paso 6: Operaciones con cada tipo
"Ahora mostramos que cada tipo permite operaciones diferentes"

## Código Inicio (escribir esto primero en vivo)

```python
# CLASE EN VIVO - Semana 3, Clase A
# Tema: Variables, Tipos de Datos y Expresiones - Perfil del Estudiante
# Herramienta: Thonny

print("=" * 60)
print("PERFIL DEL ESTUDIANTE")
print("=" * 60 + "\n")

# === VARIABLES CON DIFERENTES TIPOS ===

# STRING - Texto
nombre = "Carlos"

# INTEGER - Número entero
edad = 20

# FLOAT - Número decimal
promedio = 85.5

# BOOLEAN - Verdadero o Falso
tiene_beca = True

print(f"Nombre: {nombre}")
print(f"Edad: {edad}")
print(f"Promedio: {promedio}")
print(f"Tiene beca: {tiene_beca}")
```

## Solución Esperada

```python
# CLASE EN VIVO - Semana 3, Clase A
# Tema: Variables, Tipos de Datos y Expresiones
# Herramienta: Thonny

print("=" * 60)
print("SISTEMA DE PERFIL DEL ESTUDIANTE")
print("=" * 60 + "\n")

# === PASO 1: Crear un perfil de ejemplo ===

nombre_ejemplo = "Carlos García"
edad_ejemplo = 20
carrera = "Ingeniería en Sistemas"
semestre = 3
gpa_ejemplo = 3.85  # Grade Point Average
horas_estudio_semana = 15.5

print("PERFIL DE EJEMPLO:")
print(f"  Nombre: {nombre_ejemplo}")
print(f"  Edad: {edad_ejemplo} años")
print(f"  Carrera: {carrera}")
print(f"  Semestre: {semestre}")
print(f"  GPA: {gpa_ejemplo}")
print(f"  Horas de estudio/semana: {horas_estudio_semana}")

# === PASO 2: Mostrar tipos de datos ===

print("\n" + "-" * 60)
print("TIPOS DE DATOS:")
print(f"  nombre_ejemplo es: {type(nombre_ejemplo).__name__}")
print(f"  edad_ejemplo es: {type(edad_ejemplo).__name__}")
print(f"  semestre es: {type(semestre).__name__}")
print(f"  gpa_ejemplo es: {type(gpa_ejemplo).__name__}")
print(f"  horas_estudio_semana es: {type(horas_estudio_semana).__name__}")

# === PASO 3: Pedir datos del usuario ===

print("\n\n" + "=" * 60)
print("REGISTRA TU PERFIL")
print("=" * 60 + "\n")

# Texto: no necesita conversión
tu_nombre = input("¿Cuál es tu nombre completo? ")
tu_carrera = input("¿Cuál es tu carrera? ")

# Números: necesitan conversión con int() o float()
tu_edad_texto = input("¿Cuántos años tienes? ")
tu_edad = int(tu_edad_texto)

tu_semestre_texto = input("¿En qué semestre estás? ")
tu_semestre = int(tu_semestre_texto)

tu_gpa_texto = input("¿Cuál es tu GPA? (ejemplo: 3.50) ")
tu_gpa = float(tu_gpa_texto)

tu_horas_texto = input("¿Cuántas horas estudias por semana? ")
tu_horas = float(tu_horas_texto)

# === PASO 4: Mostrar el perfil del usuario ===

print("\n" + "-" * 60)
print("TU PERFIL:")
print("-" * 60)
print(f"\nNombre: {tu_nombre}")
print(f"Carrera: {tu_carrera}")
print(f"Edad: {tu_edad} años")
print(f"Semestre: {tu_semestre}")
print(f"GPA: {tu_gpa}")
print(f"Horas de estudio por semana: {tu_horas}")

# === PASO 5: Operaciones con números ===

print("\n" + "-" * 60)
print("CÁLCULOS SOBRE TU PERFIL:")
print("-" * 60)

# Cálculos con INT
anos_para_graduacion = 5 - tu_semestre + 1
print(f"\nSi cada carrera dura 5 semestres:")
print(f"  Te faltan {anos_para_graduacion} semestre(s)")

# Cálculos con FLOAT
horas_totales_semestre = tu_horas * 16  # 16 semanas por semestre
print(f"\nHoras de estudio:")
print(f"  Por semestre (16 semanas): {horas_totales_semestre} horas")

horas_por_dia = tu_horas / 7
print(f"  Por día (en promedio): {horas_por_dia:.2f} horas")

# Cálculos con STRING
nombre_en_mayuscula = tu_nombre.upper()
nombre_en_minuscula = tu_nombre.lower()
print(f"\nVariaciones de tu nombre:")
print(f"  Mayúscula: {nombre_en_mayuscula}")
print(f"  Minúscula: {nombre_en_minuscula}")

# === PASO 6: Variables booleanas ===

print("\n" + "-" * 60)
print("INFORMACIÓN ADICIONAL:")
print("-" * 60 + "\n")

tienes_beca_texto = input("¿Tienes beca? (si/no) ")
tienes_beca = tienes_beca_texto.lower() == "si"

tienes_trabajo_texto = input("¿Trabajas mientras estudias? (si/no) ")
tienes_trabajo = tienes_trabajo_texto.lower() == "si"

es_tiempo_completo = not tienes_trabajo

print(f"\nEstudiante a tiempo completo: {es_tiempo_completo}")
print(f"Tienes beca: {tienes_beca}")
print(f"Trabaja: {tienes_trabajo}")

# === PASO 7: Resumen con todos los tipos ===

print("\n\n" + "=" * 60)
print("RESUMEN COMPLETO DEL PERFIL")
print("=" * 60)

print(f"\nDatos personales (STRING):")
print(f"  Nombre: {tu_nombre}")
print(f"  Carrera: {tu_carrera}")

print(f"\nDatos académicos (INT y FLOAT):")
print(f"  Edad: {tu_edad}")
print(f"  Semestre: {tu_semestre}")
print(f"  GPA: {tu_gpa}")

print(f"\nDatos de dedicación (FLOAT):")
print(f"  Horas/semana: {tu_horas}")
print(f"  Horas/semestre: {horas_totales_semestre}")

print(f"\nEsado académico (BOOLEAN):")
print(f"  Con beca: {tienes_beca}")
print(f"  Con trabajo: {tienes_trabajo}")
print(f"  Tiempo completo: {es_tiempo_completo}")

# === PASO 8: Comparaciones ===

print("\n" + "-" * 60)
print("COMPARACIONES CON EL ESTUDIANTE EJEMPLO:")
print("-" * 60)

diferencia_edad = tu_edad - edad_ejemplo
print(f"\nEdad:")
print(f"  Estudiante ejemplo: {edad_ejemplo}")
print(f"  Tú: {tu_edad}")
if diferencia_edad > 0:
    print(f"  (Tú eres {diferencia_edad} año(s) mayor)")
elif diferencia_edad < 0:
    print(f"  (Tú eres {abs(diferencia_edad)} año(s) menor)")
else:
    print(f"  (Mismo edad)")

gpa_mejor = tu_gpa > gpa_ejemplo
print(f"\nGPA:")
print(f"  Estudiante ejemplo: {gpa_ejemplo}")
print(f"  Tú: {tu_gpa}")
if gpa_mejor:
    print(f"  Tú tienes un GPA {tu_gpa - gpa_ejemplo:.2f} puntos más alto")
else:
    print(f"  El estudiante ejemplo tiene {gpa_ejemplo - tu_gpa:.2f} puntos más")

print("\n" + "=" * 60)
```

## Preguntas para la Clase

1. **¿Por qué input() siempre retorna un STRING, aunque escribas números?**
   - Respuesta esperada: Porque input() toma el texto que escribes directamente. Si escribes "20", es el STRING "20", no el NÚMERO 20.

2. **¿Cuál es la diferencia entre int() y float()?**
   - Respuesta esperada: int() convierte a número entero (sin decimales), float() convierte a número decimal.

3. **¿Qué pasa si intentas sumar un STRING y un INT?**
   - Respuesta esperada: Error. Python no puede sumar "20" + 20. Necesita convertir uno de ellos primero.

4. **¿Puedes hacer operaciones matemáticas con STRING?**
   - Respuesta esperada: Algunas: "nombre" * 3 = "nombrenom breNombre" (repetición). Pero no suma normal.

5. **¿Cómo sabemos qué tipo tiene una variable?**
   - Respuesta esperada: Usando la función type(variable) que nos dice el tipo.

## Variación Avanzada (si hay tiempo)

```python
# Crear un diccionario (estructura de datos) para el perfil

perfil_estudiante = {
    "nombre": tu_nombre,
    "carrera": tu_carrera,
    "edad": tu_edad,
    "semestre": tu_semestre,
    "gpa": tu_gpa,
    "horas_estudio": tu_horas,
    "tiene_beca": tienes_beca,
    "trabaja": tienes_trabajo
}

print("\nPERFIL COMO ESTRUCTURA (DICCIONARIO):")
for clave, valor in perfil_estudiante.items():
    print(f"  {clave}: {valor} ({type(valor).__name__})")
```

