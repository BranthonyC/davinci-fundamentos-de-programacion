# 🎯 Reto Clase B - Refinamiento en Vivo

## ⏱️ Tiempo estimado: 30 min
## 🛠️ Herramienta recomendada: VSCode / Python Tutor

## 📋 Descripción
En Clase A, creamos el esqueleto del programa generador de reportes. En Clase B, lo llenamos de contenido.

El profesor toma el esqueleto de Clase A y **implementa función por función**. Después de cada implementación, la prueba. Muestra cómo el programa crece incrementalmente.

Objetivo: Ver que el diseño top-down hace que **implementar sea fácil**: cada función es pequeña, sus responsabilidades claras, y las pruebas simples.

## 🎬 Guión para el Profesor (Live Coding)

### Paso 1: Revisa el esqueleto de Clase A
"Ayer creamos esto. Hoy vamos a llenar los detalles, uno a uno."

Muestra el código del esqueleto.

### Paso 2: Implementa la primera función
"Empecemos con obtener_estudiantes(). ¿Qué debe hacer? Pedir nombre y notas."

```python
def obtener_estudiantes():
    """Solicita nombre y notas. Retorna diccionario o None si termina"""
    nombre = input("\nNombre (o 'fin' para terminar): ")
    
    if nombre.lower() == "fin":
        return None
    
    print("Ingresa 3 notas:")
    notas = []
    for i in range(1, 4):
        try:
            nota = float(input(f"  Nota {i}: "))
            notas.append(nota)
        except ValueError:
            print("Error: Ingresa un número")
            return None
    
    return {
        "nombre": nombre,
        "notas": notas
    }
```

"Pruebo esta función antes de continuar."

### Paso 3: Prueba la función
```python
# Prueba rápida (comentada o en una sección de pruebas)
# resultado = obtener_estudiantes()
# print(resultado)
```

### Paso 4: Implementa la segunda función
```python
def calcular_promedio(notas):
    """Calcula el promedio de una lista de notas"""
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)
```

"Esta es fácil. ¿Ven? La abstracción top-down hace que cada función sea simple."

### Paso 5: Prueba la segunda función
```python
# Prueba
print(calcular_promedio([80, 90, 85]))  # Esperado: 85.0
```

### Paso 6: Implementa la tercera función
```python
def determinar_estado(promedio):
    """Retorna 'Aprobado' si promedio >= 70, 'Reprobado' si no"""
    if promedio >= 70:
        return "Aprobado"
    else:
        return "Reprobado"
```

"Otra función simple."

### Paso 7: Implementa la cuarta función
```python
def mostrar_reporte(nombre, promedio, estado):
    """Imprime un reporte formateado con los datos"""
    print("\n" + "="*50)
    print("REPORTE DE ESTUDIANTE")
    print("="*50)
    print(f"Nombre: {nombre}")
    print(f"Promedio: {promedio:.2f}/100")
    print(f"Estado: {estado}")
    print("="*50)
```

### Paso 8: Completa main() sin cambios
"La función main() ya está bien hecha. Solo llamamos a las otras funciones en orden."

### Paso 9: Ejecuta el programa completo
"Ahora ejecutamos y probamos con datos reales."

Simula:
```
Nombre: Juan
Ingresa 3 notas:
  Nota 1: 85
  Nota 2: 90
  Nota 3: 80

==================================================
REPORTE DE ESTUDIANTE
==================================================
Nombre: Juan
Promedio: 85.00/100
Estado: Aprobado
==================================================

Nombre: fin
Total de estudiantes procesados: 1
```

### Paso 10: Reflexión
"¿Vieron? Comenzamos con un esqueleto claro. Implementamos cada función. Probamos incremental. Al final, todo funciona. Esto es **ingeniería de software real**."

## 💻 Código Inicio (escribir en vivo)

```python
# IMPLEMENTACIÓN NIVEL 2 - Llenas los stubs de Clase A

def obtener_estudiantes():
    """Solicita nombre y notas. Retorna diccionario o None si termina"""
    nombre = input("\nNombre (o 'fin' para terminar): ")
    
    if nombre.lower() == "fin":
        return None
    
    print("Ingresa 3 notas:")
    notas = []
    for i in range(1, 4):
        try:
            nota = float(input(f"  Nota {i}: "))
            notas.append(nota)
        except ValueError:
            print("Error: Ingresa un número válido")
            return None
    
    return {
        "nombre": nombre,
        "notas": notas
    }


def calcular_promedio(notas):
    """Calcula el promedio de una lista de notas"""
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)


def determinar_estado(promedio):
    """Retorna 'Aprobado' si promedio >= 70, 'Reprobado' si no"""
    if promedio >= 70:
        return "Aprobado"
    else:
        return "Reprobado"


def mostrar_reporte(nombre, promedio, estado):
    """Imprime un reporte formateado con los datos"""
    print("\n" + "="*50)
    print("REPORTE DE ESTUDIANTE")
    print("="*50)
    print(f"Nombre: {nombre}")
    print(f"Promedio: {promedio:.2f}/100")
    print(f"Estado: {estado}")
    
    # Agregar un mensaje personalizado según el estado
    if estado == "Aprobado":
        print("¡Felicidades!")
    else:
        print("Intenta mejora en el próximo período")
    
    print("="*50)


def main():
    """Función principal que coordina todo el flujo"""
    estudiantes = []
    
    while True:
        estudiante = obtener_estudiantes()
        if estudiante is None:
            break
        
        promedio = calcular_promedio(estudiante["notas"])
        estado = determinar_estado(promedio)
        mostrar_reporte(estudiante["nombre"], promedio, estado)
        estudiantes.append(estudiante)
    
    print(f"\nTotal de estudiantes procesados: {len(estudiantes)}")


if __name__ == "__main__":
    main()
```

## ✅ Solución Esperada

Cuando se ejecuta con datos:
```
Nombre: Maria
Ingresa 3 notas:
  Nota 1: 92
  Nota 2: 88
  Nota 3: 95

==================================================
REPORTE DE ESTUDIANTE
==================================================
Nombre: Maria
Promedio: 91.67/100
Estado: Aprobado
¡Felicidades!
==================================================

Nombre: Carlos
Ingresa 3 notas:
  Nota 1: 65
  Nota 2: 70
  Nota 3: 68

==================================================
REPORTE DE ESTUDIANTE
==================================================
Nombre: Carlos
Promedio: 67.67/100
Estado: Reprobado
Intenta mejora en el próximo período
==================================================

Nombre: fin

Total de estudiantes procesados: 2
```

## 🤔 Preguntas para la Clase
- ¿Fue fácil implementar cada función? ¿Por qué?
- ¿Qué hubiera pasado si NO tuviéramos el esqueleto de Clase A?
- ¿Cuál función fue la más fácil de implementar? ¿La más difícil?
- ¿Si queremos cambiar el nivel de aprobación de 70 a 60, dónde lo hacemos?
- ¿Cuántas partes del código se ven afectadas si cambiamos determinar_estado()?

## 🔥 Variación Avanzada (si hay tiempo)

Agreguen una función para guardar resultados:

```python
def guardar_reporte(estudiante, promedio, estado):
    """Guarda el reporte en un archivo de texto"""
    with open("reportes.txt", "a") as archivo:
        archivo.write(f"Nombre: {estudiante['nombre']}\n")
        archivo.write(f"Promedio: {promedio:.2f}\n")
        archivo.write(f"Estado: {estado}\n")
        archivo.write("-" * 30 + "\n")

# Luego, en main(), después de mostrar_reporte():
# guardar_reporte(estudiante, promedio, estado)
```

¡Y ahora el programa persiste datos!

