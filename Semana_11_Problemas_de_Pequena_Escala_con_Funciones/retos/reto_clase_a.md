# 🎯 Reto Clase A - Constructor de Calculadora Modular

## ⏱️ Tiempo estimado: 25 min
## 🛠️ Herramienta recomendada: Python Tutor / VSCode

## 📋 Descripción
Este reto es un proyecto pequeño pero REAL: construir una calculadora donde cada operación es su propia función.

Los estudiantes ven cómo funciones especializadas (sumar, restar, multiplicar, dividir) se combinan bajo una función principal (main) que orquesta todo. Es un ejemplo práctico de cómo los programas reales se construyen: **funciones pequeñas que hacen UNA COSA bien, coordinadas por una función principal**.

El profesor construye esto EN VIVO, función por función. Después de cada función, la prueba. Al final, todo "hace clic" y funciona.

## 🎬 Guión para el Profesor (Live Coding)

### Paso 1: Plantea el problema
"Voy a crear una calculadora. Pero NO voy a copiar la lógica de cada operación. Cada operación será su propia función. ¿Por qué? Porque si quiero cambiar cómo suma, cambio en un lugar. ¡Simple!"

### Paso 2: Escribe la función sumar()
```python
def sumar(a, b):
    return a + b
```
"Esto es obvio, pero miren cómo se lee: sumar(3, 5). ¡Claro! Una función, un trabajo."

### Paso 3: Escribe restar(), multiplicar(), dividir()
```python
def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: División por cero"
    return a / b
```
"Noten que en dividir() agregué una validación. ¿Por qué? Porque la función es responsable de evitar datos malos."

### Paso 4: Escribe mostrar_menu()
```python
def mostrar_menu():
    print("\n=== CALCULADORA ===")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")
```
"Esta función no retorna nada, solo imprime. Es pequeña, fácil de leer, fácil de mantener."

### Paso 5: Escribe main()
"Ahora la función principal que coordina todo:"

```python
def main():
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ")
        
        if opcion == "5":
            print("¡Adiós!")
            break
        
        if opcion in ["1", "2", "3", "4"]:
            try:
                num1 = float(input("Primer número: "))
                num2 = float(input("Segundo número: "))
            except ValueError:
                print("Error: Ingresa números válidos")
                continue
            
            if opcion == "1":
                resultado = sumar(num1, num2)
            elif opcion == "2":
                resultado = restar(num1, num2)
            elif opcion == "3":
                resultado = multiplicar(num1, num2)
            elif opcion == "4":
                resultado = dividir(num1, num2)
            
            print(f"Resultado: {resultado}")
```

### Paso 6: Prueba cada función antes de main()
```python
# Pruebas rápidas
print(sumar(5, 3))      # Esperado: 8
print(restar(10, 4))    # Esperado: 6
print(multiplicar(3, 7))  # Esperado: 21
print(dividir(20, 4))   # Esperado: 5.0
print(dividir(20, 0))   # Esperado: Error: División por cero
```

### Paso 7: Ejecuta la calculadora
"Ahora ejecutamos y probamos. Cada función funciona. El código es modular, legible, testeable."

### Paso 8: Reflexión
"¿Qué pasó? Comenzamos con 5 funciones pequeñas. Las coordinamos en main(). Eso es arquitectura de software en miniatura. ¡Así se hacen los programas reales!"

## 💻 Código Inicio (escribir en vivo)

```python
# OPERACIONES BÁSICAS

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: División por cero"
    return a / b


# INTERFAZ DE USUARIO

def mostrar_menu():
    print("\n=== CALCULADORA MODULAR ===")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")


# FUNCIÓN PRINCIPAL QUE COORDINA

def main():
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ")
        
        if opcion == "5":
            print("¡Adiós!")
            break
        
        if opcion in ["1", "2", "3", "4"]:
            try:
                num1 = float(input("Primer número: "))
                num2 = float(input("Segundo número: "))
            except ValueError:
                print("Error: Ingresa números válidos")
                continue
            
            if opcion == "1":
                resultado = sumar(num1, num2)
            elif opcion == "2":
                resultado = restar(num1, num2)
            elif opcion == "3":
                resultado = multiplicar(num1, num2)
            elif opcion == "4":
                resultado = dividir(num1, num2)
            
            print(f"Resultado: {resultado}")


# EJECUTA LA CALCULADORA
if __name__ == "__main__":
    main()
```

## ✅ Solución Esperada

Cuando el usuario elige "1" e ingresa 10 y 5:
```
=== CALCULADORA MODULAR ===
1. Sumar
2. Restar
3. Multiplicar
4. Dividir
5. Salir
Elige una opción: 1
Primer número: 10
Segundo número: 5
Resultado: 15
```

Cuando elige "4" e ingresa 20 y 0:
```
Resultado: Error: División por cero
```

## 🤔 Preguntas para la Clase
- ¿Qué pasa si queremos agregar una operación nueva (ej: potencia)? ¿Cuánto código hay que cambiar?
- ¿Qué hace dividir(a, b) si b == 0? ¿Por qué lo chequea?
- ¿Qué es try-except? ¿Por qué lo usamos en main()?
- Si encontramos un error en la función sumar(), ¿dónde lo arreglamos?
- ¿Por qué main() usa while True en lugar de un if?

## 🔥 Variación Avanzada (si hay tiempo)

Agreguen más operaciones:
```python
def potencia(a, b):
    return a ** b

def raiz_cuadrada(a):
    if a < 0:
        return "Error: No existe raíz de números negativos"
    return a ** 0.5

def modulo(a, b):
    return a % b
```

Luego expandan main() para aceptar estas nuevas operaciones. ¿Ven cómo la modularidad facilita agregar características nuevas?

