# 🎯 Reto Clase A - La Caja de Herramientas

## ⏱️ Tiempo estimado: 25 min
## 🛠️ Herramienta recomendada: VSCode / Thonny

## 📋 Descripción
Este reto introduce **diseño bottom-up**: empezar construyendo funciones pequeñas y utilidad, luego combinarlas en funciones mayores.

A diferencia de top-down (donde empezamos con una visión grande), en bottom-up:
1. Identificamos las operaciones MÁS PEQUEÑAS que podemos necesitar
2. Las implementamos (y probamos independientemente)
3. Las combinamos en operaciones más complejas

Es como construir con bloques LEGO: bloques pequeños → estructuras medianas → edificios grandes.

El profesor construye una "librería de utilidades" en vivo. Funciones para validar datos, formatear, calcular. Son funciones "tontas" y básicas, pero son las herramientas.

## 🎬 Guión para el Profesor (Live Coding)

### Paso 1: Explica la filosofía
"Hoy vamos al opuesto de semana pasada. No empezamos con 'qué hace el programa grande'. Empezamos con 'qué funciones pequeñas necesitaré'."

### Paso 2: Construcción de la Caja 1 - Validadores
"Necesito funciones que validen datos. Son simples pero útiles."

```python
def es_nombre_valido(nombre):
    """Retorna True si el nombre no está vacío"""
    return len(nombre) > 0

def es_nota_valida(nota):
    """Retorna True si la nota está entre 0 y 100"""
    try:
        numero = float(nota)
        return 0 <= numero <= 100
    except:
        return False

def es_edad_valida(edad):
    """Retorna True si la edad está entre 0 y 120"""
    try:
        numero = int(edad)
        return 0 <= numero <= 120
    except:
        return False
```

### Paso 3: Construcción de la Caja 2 - Formateadores
"Ahora necesito funciones que formateen la salida."

```python
def formatear_nombre(nombre):
    """Convierte a título (primera letra mayúscula)"""
    return nombre.strip().title()

def formatear_nota(nota):
    """Retorna la nota con 2 decimales"""
    return f"{float(nota):.2f}"

def formatear_edad(edad):
    """Retorna la edad como entero"""
    return int(edad)
```

### Paso 4: Construcción de la Caja 3 - Calculadores
"Ahora funciones que calculen cosas."

```python
def calcular_promedio(notas):
    """Calcula el promedio de una lista"""
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)

def calcular_porcentaje(parte, total):
    """Calcula qué porcentaje es parte de total"""
    if total == 0:
        return 0
    return (parte / total) * 100

def obtener_categoria_edad(edad):
    """Clasifica la edad en categoría"""
    if edad < 13:
        return "Niño"
    elif edad < 18:
        return "Adolescente"
    elif edad < 65:
        return "Adulto"
    else:
        return "Adulto Mayor"
```

### Paso 5: Prueba cada utilidad independientemente
"Probamos cada función de la caja de herramientas. No necesita el programa completo."

```python
# Pruebas
print(es_nombre_valido("Juan"))        # True
print(es_nota_valida(85))              # True
print(es_nota_valida(150))             # False
print(formatear_nombre("juan perez"))  # Juan Perez
print(calcular_promedio([85, 90, 80])) # 85.0
print(obtener_categoria_edad(15))      # Adolescente
```

### Paso 6: Combina las herramientas en funciones mayores
"Ahora uso estas herramientas pequeñas para hacer algo mayor."

```python
def crear_perfil_estudiante(nombre, edad, notas):
    """Crea un perfil completo validando y formateando"""
    # Validar
    if not es_nombre_valido(nombre) or not es_edad_valida(edad):
        return None
    
    # Formatear
    nombre_formateado = formatear_nombre(nombre)
    edad_formateada = formatear_edad(edad)
    categoria = obtener_categoria_edad(edad_formateada)
    
    # Calcular
    promedio = calcular_promedio(notas)
    promedio_formateado = formatear_nota(promedio)
    
    # Retornar perfil
    return {
        "nombre": nombre_formateado,
        "edad": edad_formateada,
        "categoria": categoria,
        "promedio": promedio_formateado
    }
```

### Paso 7: Usa la función combinada
```python
perfil = crear_perfil_estudiante("juan perez", 17, [85, 90, 88])
print(perfil)
# Esperado: {'nombre': 'Juan Perez', 'edad': 17, 'categoria': 'Adolescente', 'promedio': '87.67'}
```

### Paso 8: Reflexión
"Bottom-up es como construir una casa: primero tienes ladrillos (funciones pequeñas), luego paredes (funciones medianas), luego la casa completa. Cada parte es reutilizable. Cada parte se prueba sola."

## 💻 Código Inicio (escribir en vivo)

```python
# === HERRAMIENTAS NIVEL 1: VALIDADORES ===

def es_nombre_valido(nombre):
    """Retorna True si el nombre no está vacío"""
    return len(nombre.strip()) > 0

def es_nota_valida(nota):
    """Retorna True si la nota está entre 0 y 100"""
    try:
        numero = float(nota)
        return 0 <= numero <= 100
    except:
        return False

def es_edad_valida(edad):
    """Retorna True si la edad está entre 0 y 120"""
    try:
        numero = int(edad)
        return 0 <= numero <= 120
    except:
        return False


# === HERRAMIENTAS NIVEL 2: FORMATEADORES ===

def formatear_nombre(nombre):
    """Convierte a título (primera letra mayúscula)"""
    return nombre.strip().title()

def formatear_nota(nota):
    """Retorna la nota con 2 decimales"""
    return f"{float(nota):.2f}"

def formatear_edad(edad):
    """Retorna la edad como entero"""
    return int(edad)


# === HERRAMIENTAS NIVEL 3: CALCULADORES ===

def calcular_promedio(notas):
    """Calcula el promedio de una lista"""
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)

def obtener_categoria_edad(edad):
    """Clasifica la edad en categoría"""
    if edad < 13:
        return "Niño"
    elif edad < 18:
        return "Adolescente"
    elif edad < 65:
        return "Adulto"
    else:
        return "Adulto Mayor"


# === NIVEL 4: COMBINAR HERRAMIENTAS ===

def crear_perfil_estudiante(nombre, edad, notas):
    """Crea un perfil usando todas las herramientas"""
    if not es_nombre_valido(nombre) or not es_edad_valida(edad):
        return None
    
    nombre_fmt = formatear_nombre(nombre)
    edad_fmt = formatear_edad(edad)
    categoria = obtener_categoria_edad(edad_fmt)
    promedio = calcular_promedio(notas)
    promedio_fmt = formatear_nota(promedio)
    
    return {
        "nombre": nombre_fmt,
        "edad": edad_fmt,
        "categoria": categoria,
        "promedio": promedio_fmt
    }


# === PRUEBAS ===
if __name__ == "__main__":
    perfil = crear_perfil_estudiante("juan perez", 17, [85, 90, 88])
    print(perfil)
```

## ✅ Solución Esperada

```
{'nombre': 'Juan Perez', 'edad': 17, 'categoria': 'Adolescente', 'promedio': '87.67'}
```

## 🤔 Preguntas para la Clase
- ¿Cuál es la diferencia entre top-down y bottom-up?
- ¿Cuándo usarías bottom-up? (cuando sabes qué operaciones necesitarás)
- ¿Cuándo usarías top-down? (cuando no sabes bien la estructura)
- ¿Podrías reutilizar es_nota_valida() en otro programa? ¿Por qué?
- ¿Qué pasaría si una función pequeña tiene un bug?

## 🔥 Variación Avanzada (si hay tiempo)

Agreguen más herramientas:
```python
def tiene_notas_altas(notas, umbral=85):
    """Retorna True si todas las notas están por encima del umbral"""
    return all(nota >= umbral for nota in notas)

def obtener_estudiante_mejor(estudiantes):
    """Retorna el estudiante con mejor promedio"""
    if not estudiantes:
        return None
    return max(estudiantes, key=lambda e: float(e["promedio"]))

# Y úsenlas:
estudiantes = [
    crear_perfil_estudiante("Juan", 17, [85, 90, 88]),
    crear_perfil_estudiante("Maria", 18, [92, 95, 93]),
    crear_perfil_estudiante("Carlos", 16, [70, 75, 72])
]

mejor = obtener_estudiante_mejor(estudiantes)
print(f"Mejor estudiante: {mejor['nombre']} con {mejor['promedio']}")
```

