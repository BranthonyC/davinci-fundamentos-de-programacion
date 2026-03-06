# 🎯 Reto Clase A - Descompón el Problema

## ⏱️ Tiempo estimado: 25 min
## 🛠️ Herramienta recomendada: Excalidraw / Pizarra + VSCode

## 📋 Descripción
Este reto introduce **diseño top-down**: empezar por la visión general y descomponer en partes más pequeñas.

Los estudiantes reciben un problema grande: "Construir un generador de reportes de estudiantes". 

**EN VIVO**, el profesor y los estudiantes:
1. Discuten qué debe hacer el programa
2. Lo descomponen en funciones principales (no detalles)
3. Dibujan un diagrama jerárquico
4. Escriben el esqueleto: solo nombres de funciones y docstrings, sin implementación

Al final, tienen un "mapa" del programa. Es un juego de jerarquía y abstracción.

## 🎬 Guión para el Profesor (Live Coding)

### Paso 1: Plantea el problema
"Vamos a crear un programa para generar reportes de estudiantes. Datos: nombre, edad, notas. Debe calcular promedio y asignar un estado (aprobado/reprobado).

¿Qué necesitamos? No sé. ¿Ustedes?"

### Paso 2: Brainstorm con la clase
Escucha ideas:
- "Ingresar estudiantes"
- "Calcular promedio"
- "Generar reporte"
- "Guardar en archivo"

Escribe en la pizarra:
```
PROGRAMA: Generador de Reportes
├── Ingresar datos de estudiantes
├── Calcular promedio por estudiante
├── Determinar estado (aprobado/reprobado)
├── Generar reporte
└── Mostrar o guardar reporte
```

### Paso 3: Dibuja la jerarquía
En Excalidraw o la pizarra:
```
                    main()
                    /  |  \
                   /   |   \
         obtener_   calcular_  mostrar_
         estudiantes promedio   reporte
```

"Esto es top-down: empezamos con main(), que es el 'quién' coordina. Luego, cada función hace un trabajo."

### Paso 4: Traduce a Python - esqueleto
"Ahora escribo el programa. Pero solo la estructura. Sin detalles."

```python
def obtener_estudiantes():
    """Recolecta nombre y notas de un estudiante"""
    pass

def calcular_promedio(notas):
    """Calcula el promedio de una lista de notas"""
    pass

def determinar_estado(promedio):
    """Retorna 'Aprobado' o 'Reprobado' según el promedio"""
    pass

def mostrar_reporte(nombre, promedio, estado):
    """Imprime un reporte formateado"""
    pass

def main():
    """Coordina la lectura de datos y generación de reportes"""
    estudiante = obtener_estudiantes()
    promedio = calcular_promedio(estudiante["notas"])
    estado = determinar_estado(promedio)
    mostrar_reporte(estudiante["nombre"], promedio, estado)

if __name__ == "__main__":
    main()
```

"Vean: NO hay detalles. Solo estructura. Es como un esqueleto."

### Paso 5: Reflexión
"¿Ven cómo el programa se lee como inglés? obtener_estudiantes(), calcular_promedio(), mostrar_reporte(). Esto es **abstracción**. Hemos escondido la complejidad en funciones pequeñas."

### Paso 6: Refina el esqueleto
"Ahora, ¿qué detalles faltan? ¿Cuántos estudiantes? ¿Un bucle?"

```python
def main():
    """Coordina la lectura de datos y generación de reportes"""
    estudiantes = []
    
    while True:
        estudiante = obtener_estudiantes()
        if estudiante is None:
            break
        
        promedio = calcular_promedio(estudiante["notas"])
        estado = determinar_estado(promedio)
        mostrar_reporte(estudiante["nombre"], promedio, estado)
        estudiantes.append(estudiante)
    
    print(f"Se procesaron {len(estudiantes)} estudiantes")
```

"Agregamos un while y una lista. Pero la estructura es la misma."

### Paso 7: Reflexión final
"Top-down significa: vemos el bosque primero (main), luego los árboles (funciones), luego las ramas (detalles). Es la forma natural de pensar en problemas grandes."

## 💻 Código Inicio (escribir en vivo)

```python
# ESQUELETO TOP-DOWN: Solo estructura, sin detalles

def obtener_estudiantes():
    """Solicita nombre y notas. Retorna diccionario o None si termina"""
    pass

def calcular_promedio(notas):
    """Calcula el promedio de una lista de notas"""
    pass

def determinar_estado(promedio):
    """Retorna 'Aprobado' si promedio >= 70, 'Reprobado' si no"""
    pass

def mostrar_reporte(nombre, promedio, estado):
    """Imprime un reporte formateado con los datos"""
    pass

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

El código anterior es **la solución esperada para esta clase**: el esqueleto completo. No ejecuta nada útil (pass no hace nada), pero la estructura está clara.

Cuando se ejecute:
```
(Nada visible, porque todas las funciones hacen 'pass')
```

## 🤔 Preguntas para la Clase
- ¿Por qué empezamos con "¿qué debe hacer?" en lugar de "¿cómo lo hago?"?
- ¿Cuántos niveles de jerarquía ve en este programa?
- ¿Qué pasaría si implementamos calcular_promedio() incorrectamente? ¿Cuánto del programa se rompe?
- ¿Podrían reutilizar calcular_promedio() en otro programa? ¿Por qué?
- ¿Qué funciones creen que son más fáciles de implementar? ¿Cuáles más difíciles?

## 🔥 Variación Avanzada (si hay tiempo)

Agrega un nivel más de jerarquía:
```python
def crear_estudiante(nombre, notas):
    """Crea un diccionario con los datos del estudiante"""
    pass

def generar_reporte_estudiante(estudiante):
    """Genera todo el reporte para UN estudiante"""
    promedio = calcular_promedio(estudiante["notas"])
    estado = determinar_estado(promedio)
    mostrar_reporte(estudiante["nombre"], promedio, estado)

def main():
    """Versión refinada con función auxiliar"""
    estudiantes = []
    
    while True:
        nombre = input("Nombre (o 'fin'): ")
        if nombre.lower() == "fin":
            break
        
        notas = [float(input(f"Nota {i+1}: ")) for i in range(3)]
        estudiante = crear_estudiante(nombre, notas)
        
        generar_reporte_estudiante(estudiante)
        estudiantes.append(estudiante)
```

¿Ven cómo el programa crece de forma ordenada?

