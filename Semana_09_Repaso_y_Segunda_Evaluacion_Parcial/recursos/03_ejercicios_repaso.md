# Ejercicios de Repaso Completo

## Bloque 1: Variables y Tipos (10 ejercicios)

### 1. Conversión de Tipos
```
Dado el string "42", conviértelo a int, luego a float, 
luego de vuelta a string. Imprime cada uno.
```

Solución:
```python
numero_texto = "42"
entero = int(numero_texto)
decimal = float(entero)
texto = str(decimal)

print(f"String original: {numero_texto}")
print(f"Como int: {entero}")
print(f"Como float: {decimal}")
print(f"De vuelta a string: {texto}")
```

### 2. Intercambio de Variables
```
Si a=5 y b=10, intercambia sus valores sin usar variable temporal.
```

Solución:
```python
a = 5
b = 10
print(f"Antes: a={a}, b={b}")

# Intercambio
a, b = b, a
print(f"Después: a={a}, b={b}")
```

### 3. Detección de Tipo
```
Escribe un programa que pida un valor y determine su tipo.
```

Solución:
```python
valor = input("Ingresa un valor: ")

if valor.isdigit():
    print(f"{valor} es un número entero")
elif valor.replace('.', '', 1).isdigit():
    print(f"{valor} es un número decimal")
else:
    print(f"{valor} es texto")
```

## Bloque 2: Operadores (10 ejercicios)

### 4. Calculadora Simple
```
Crea una calculadora que sum, resta, multiplica y divide dos números.
```

Solución:
```python
num1 = float(input("Número 1: "))
num2 = float(input("Número 2: "))

print(f"Suma: {num1 + num2}")
print(f"Resta: {num1 - num2}")
print(f"Multiplicación: {num1 * num2}")
print(f"División: {num1 / num2}")
```

### 5. Resto y Cociente
```
Dado 17 y 5, encuentra el cociente y el resto.
```

Solución:
```python
dividendo = 17
divisor = 5

cociente = dividendo // divisor
resto = dividendo % divisor

print(f"{dividendo} ÷ {divisor} = {cociente} con resto {resto}")
print(f"Verificación: {divisor} × {cociente} + {resto} = {divisor * cociente + resto}")
```

### 6. Precedencia
```
¿Cuál es el resultado de: 10 + 5 * 2 - 3 / 2?
Calcula mentalmente, luego verifica con Python.
```

Solución:
```python
resultado = 10 + 5 * 2 - 3 / 2
print(f"10 + 5 * 2 - 3 / 2 = {resultado}")
# Paso a paso:
# 5 * 2 = 10
# 3 / 2 = 1.5
# 10 + 10 = 20
# 20 - 1.5 = 18.5
```

## Bloque 3: Comparación y Lógica (10 ejercicios)

### 7. Mayor de Dos Números
```
Compara dos números y determina cuál es mayor.
```

Solución:
```python
a = float(input("Número 1: "))
b = float(input("Número 2: "))

if a > b:
    print(f"{a} es mayor que {b}")
elif b > a:
    print(f"{b} es mayor que {a}")
else:
    print(f"{a} y {b} son iguales")
```

### 8. Rango Válido
```
Verifica si un número está entre 0 y 100 (inclusive).
```

Solución:
```python
numero = int(input("Ingresa un número: "))

if 0 <= numero <= 100:
    print("Número válido")
else:
    print("Número fuera de rango")
```

### 9. Lógica Combinada
```
Un estudiante aprueba si: nota >= 60 AND asistencia >= 80%
```

Solución:
```python
nota = float(input("Nota: "))
asistencia = float(input("Asistencia (%): "))

if nota >= 60 and asistencia >= 80:
    print("Aprobado")
else:
    print("Reprobado")
```

## Bloque 4: Condicionales (10 ejercicios)

### 10. Clasificación de Edad
```
Clasifica edad: Niño (<13), Adolescente (13-17), Adulto (18+)
```

Solución:
```python
edad = int(input("Edad: "))

if edad < 13:
    print("Eres un niño")
elif edad < 18:
    print("Eres un adolescente")
else:
    print("Eres un adulto")
```

### 11. Calificación Numérica a Letra
```
90-100: A, 80-89: B, 70-79: C, 60-69: D, <60: F
```

Solución:
```python
nota = int(input("Nota (0-100): "))

if nota >= 90:
    letra = "A"
elif nota >= 80:
    letra = "B"
elif nota >= 70:
    letra = "C"
elif nota >= 60:
    letra = "D"
else:
    letra = "F"

print(f"Calificación: {letra}")
```

## Bloque 5: Bucles While (10 ejercicios)

### 12. Suma Acumulada
```
Suma números hasta que el usuario ingrese 0.
```

Solución:
```python
suma = 0

while True:
    numero = int(input("Número (0 para terminar): "))
    if numero == 0:
        break
    suma = suma + numero

print(f"Suma total: {suma}")
```

### 13. Adivinanza
```
El programa elige 50, el usuario adivina (pistas: mayor/menor).
```

Solución:
```python
numero_secreto = 50
adivinado = False
intentos = 0

while not adivinado:
    intento = int(input("Adivina el número: "))
    intentos = intentos + 1
    
    if intento == numero_secreto:
        print(f"¡Correcto! Lo hiciste en {intentos} intentos")
        adivinado = True
    elif intento < numero_secreto:
        print("El número es mayor")
    else:
        print("El número es menor")
```

## Bloque 6: Bucles For (10 ejercicios)

### 14. Tabla de Multiplicar
```
Imprime la tabla del 7 (7x1 hasta 7x10).
```

Solución:
```python
numero = 7

for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")
```

### 15. Números Pares
```
Imprime todos los números pares del 1 al 50.
```

Solución:
```python
for numero in range(2, 51, 2):
    print(numero, end=" ")
print()
```

## Bloque 7: Problemas Integrados (5 ejercicios complejos)

### 16. Validación Compleja
```
Pide edad: debe ser 0-150. Pide intentos ilimitados.
```

Solución:
```python
edad_valida = False

while not edad_valida:
    try:
        edad = int(input("Edad (0-150): "))
        if 0 <= edad <= 150:
            edad_valida = True
            print(f"Edad aceptada: {edad}")
        else:
            print("Debe estar entre 0 y 150")
    except ValueError:
        print("Debes ingresar un número")
```

---

**Practica estos ejercicios hasta que los hagas sin ver las soluciones.**

