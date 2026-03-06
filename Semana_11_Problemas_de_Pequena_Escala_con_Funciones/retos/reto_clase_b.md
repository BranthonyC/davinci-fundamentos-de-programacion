# 🎯 Reto Clase B - Sistema de Calificaciones en Vivo

## ⏱️ Tiempo estimado: 30 min
## 🛠️ Herramienta recomendada: VSCode / Thonny

## 📋 Descripción
Este reto construye un **sistema de calificaciones** que muestra cómo funciones se **componen en cadena**: cada función llama a la anterior, transformando datos paso a paso.

Flujo:
1. `obtener_calificaciones()` → lista de notas
2. `calcular_promedio()` → promedio numérico
3. `obtener_letra_asignada()` → letra (A, B, C, D, F)
4. `mostrar_resultado()` → imprime todo bonito

Este patrón (entrada → transformación → salida → siguiente función) es **fundamental** en programación. Los estudiantes lo ven en vivo y lo entienden visceralmente.

## 🎬 Guión para el Profesor (Live Coding)

### Paso 1: Define la primera función
```python
def obtener_calificaciones():
    print("Ingresa las calificaciones (números del 0 al 100)")
    print("Escribe 'fin' cuando termines\n")
    
    calificaciones = []
    while True:
        entrada = input("Calificación: ")
        if entrada.lower() == "fin":
            break
        try:
            nota = float(entrada)
            if 0 <= nota <= 100:
                calificaciones.append(nota)
            else:
                print("Inválido: debe estar entre 0 y 100")
        except ValueError:
            print("Error: ingresa un número")
    
    return calificaciones
```

"Esta función RECOLECTA datos del usuario. Retorna una lista de números. Es la entrada del sistema."

### Paso 2: Define función que procesa los datos
```python
def calcular_promedio(calificaciones):
    if len(calificaciones) == 0:
        return 0
    return sum(calificaciones) / len(calificaciones)
```

"Esta función TRANSFORMA la lista en un número (promedio). Nota cómo recibe lo que la anterior retorna."

### Paso 3: Define función que evalúa
```python
def obtener_letra_asignada(promedio):
    if promedio >= 90:
        return "A"
    elif promedio >= 80:
        return "B"
    elif promedio >= 70:
        return "C"
    elif promedio >= 60:
        return "D"
    else:
        return "F"
```

"OTRA TRANSFORMACIÓN: número → letra."

### Paso 4: Define función que muestra resultado
```python
def mostrar_resultado(calificaciones, promedio, letra):
    print("\n" + "="*40)
    print("RESULTADO FINAL")
    print("="*40)
    print(f"Calificaciones ingresadas: {len(calificaciones)}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Letra asignada: {letra}")
    
    if letra == "A":
        print("¡Excelente!")
    elif letra == "B":
        print("Muy bien")
    elif letra == "C":
        print("Aprobado")
    elif letra == "D":
        print("Aprobado por poco")
    else:
        print("Reprobado")
    print("="*40)
```

"Esta función MUESTRA el resultado bonito. Recibe todo lo anterior."

### Paso 5: Escribe la función orquestadora
```python
def main():
    calificaciones = obtener_calificaciones()
    
    if len(calificaciones) > 0:
        promedio = calcular_promedio(calificaciones)
        letra = obtener_letra_asignada(promedio)
        mostrar_resultado(calificaciones, promedio, letra)
    else:
        print("No se ingresaron calificaciones")
```

"¡AQUí está la magia! Vemos cómo cada función se llama con lo que retorna la anterior. Es una **CADENA** de transformaciones."

### Paso 6: Explica el flujo en vivo
```
FLUJO:
obtener_calificaciones() → [80, 90, 85]
                            ↓
                 calcular_promedio() → 85.0
                            ↓
                obtener_letra_asignada() → "B"
                            ↓
                     mostrar_resultado()
                            ↓
                        (imprime resultado)
```

### Paso 7: Prueba interactivamente
"Ahora ejecutamos. Ingreso unas notas, y vemos cómo cada función hace su trabajo."

### Paso 8: Reflexión
"¿Qué pasó? Comenzamos con 5 funciones simples. Cada una hace ÚNA COSA. Pero juntas resuelven un problema real: evaluar estudiantes. Esto es **descomposición funcional**."

## 💻 Código Inicio (escribir en vivo)

```python
# ENTRADA: Recolectar calificaciones
def obtener_calificaciones():
    print("Ingresa las calificaciones (números del 0 al 100)")
    print("Escribe 'fin' cuando termines\n")
    
    calificaciones = []
    while True:
        entrada = input("Calificación: ")
        if entrada.lower() == "fin":
            break
        try:
            nota = float(entrada)
            if 0 <= nota <= 100:
                calificaciones.append(nota)
            else:
                print("Inválido: debe estar entre 0 y 100")
        except ValueError:
            print("Error: ingresa un número")
    
    return calificaciones


# PROCESAMIENTO 1: Calcular promedio
def calcular_promedio(calificaciones):
    if len(calificaciones) == 0:
        return 0
    return sum(calificaciones) / len(calificaciones)


# PROCESAMIENTO 2: Asignar letra
def obtener_letra_asignada(promedio):
    if promedio >= 90:
        return "A"
    elif promedio >= 80:
        return "B"
    elif promedio >= 70:
        return "C"
    elif promedio >= 60:
        return "D"
    else:
        return "F"


# SALIDA: Mostrar resultado
def mostrar_resultado(calificaciones, promedio, letra):
    print("\n" + "="*40)
    print("RESULTADO FINAL")
    print("="*40)
    print(f"Cantidad de calificaciones: {len(calificaciones)}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Letra asignada: {letra}")
    
    if letra == "A":
        print("¡Excelente!")
    elif letra == "B":
        print("Muy bien")
    elif letra == "C":
        print("Aprobado")
    elif letra == "D":
        print("Aprobado por poco")
    else:
        print("Reprobado")
    print("="*40)


# ORQUESTACIÓN: Coordinar el flujo
def main():
    calificaciones = obtener_calificaciones()
    
    if len(calificaciones) > 0:
        promedio = calcular_promedio(calificaciones)
        letra = obtener_letra_asignada(promedio)
        mostrar_resultado(calificaciones, promedio, letra)
    else:
        print("No se ingresaron calificaciones")


if __name__ == "__main__":
    main()
```

## ✅ Solución Esperada

Cuando el usuario ingresa 85, 90, 80:
```
Ingresa las calificaciones (números del 0 al 100)
Escribe 'fin' cuando termines

Calificación: 85
Calificación: 90
Calificación: 80
Calificación: fin

========================================
RESULTADO FINAL
========================================
Cantidad de calificaciones: 3
Promedio: 85.00
Letra asignada: B
Muy bien
========================================
```

## 🤔 Preguntas para la Clase
- ¿En qué orden se ejecutan las funciones dentro de main()?
- ¿Qué pasa si calificaciones está vacía?
- ¿Dónde ocurren los cambios más comunes en este código? (respuesta: en las funciones de transformación como obtener_letra_asignada)
- ¿Podríamos reutilizar calcular_promedio() en otro programa? ¿Por qué?
- ¿Por qué cada función retorna algo diferente?

## 🔥 Variación Avanzada (si hay tiempo)

Agreguen una función para mostrar análisis detallado:
```python
def mostrar_analisis_detallado(calificaciones, promedio):
    print(f"Máxima calificación: {max(calificaciones)}")
    print(f"Mínima calificación: {min(calificaciones)}")
    print(f"Rango: {max(calificaciones) - min(calificaciones)}")
    
    por_encima = [c for c in calificaciones if c > promedio]
    print(f"Calificaciones por encima del promedio: {len(por_encima)}")
```

Luego llámenla desde main():
```python
def main():
    calificaciones = obtener_calificaciones()
    
    if len(calificaciones) > 0:
        promedio = calcular_promedio(calificaciones)
        letra = obtener_letra_asignada(promedio)
        mostrar_resultado(calificaciones, promedio, letra)
        mostrar_analisis_detallado(calificaciones, promedio)  # NUEVA
    else:
        print("No se ingresaron calificaciones")
```

