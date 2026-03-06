# Clase B: Práctica Algorítmica y Preparación para Primer Parcial

## Introducción

Esta clase es práctica intensiva. Resolveremos problemas que integran conceptos de semanas 1-4:
- Algoritmos y pseudocódigo
- Variables y tipos de datos
- Expresiones aritméticas
- Operadores de comparación y lógica

---

## Ejercicio 1: Determinar Mayor de 3 Números

### Pseudocódigo

```
ALGORITMO Mayor3
  LEER a, b, c
  mayor = a
  SI b > mayor ENTONCES mayor = b
  SI c > mayor ENTONCES mayor = c
  ESCRIBIR mayor
FIN
```

### Código Python

```python
a = int(input("Número 1: "))
b = int(input("Número 2: "))
c = int(input("Número 3: "))

mayor = a
if b > mayor:
    mayor = b
if c > mayor:
    mayor = c

print(f"El mayor es: {mayor}")
```

---

## Ejercicio 2: Validar Rango de Edad

### Problema

Verifica si una persona puede entrar a un evento (18-65 años).

### Código Python

```python
edad = int(input("¿Tu edad? "))

puede_entrar = (edad >= 18) and (edad <= 65)

if puede_entrar:
    print("Puedes entrar al evento")
else:
    if edad < 18:
        print("Eres muy joven")
    else:
        print("Superaste la edad máxima")
```

---

## Ejercicio 3: Categoría de IMC

### Problema

Calcula IMC y determina categoría.

### Código Python

```python
peso = float(input("Peso (kg): "))
altura = float(input("Altura (m): "))

imc = peso / (altura ** 2)

if imc < 18.5:
    categoria = "Bajo peso"
elif imc < 25:
    categoria = "Peso normal"
elif imc < 30:
    categoria = "Sobrepeso"
else:
    categoria = "Obesidad"

print(f"Tu IMC: {imc:.2f}")
print(f"Categoría: {categoria}")
```

---

## Ejercicio 4: Número Divisible

### Problema

Verifica si un número es divisible por 2, 3, 5 o todos.

### Código Python

```python
numero = int(input("Número: "))

es_par = numero % 2 == 0
es_div_3 = numero % 3 == 0
es_div_5 = numero % 5 == 0

if es_par:
    print("Es divisible por 2")

if es_div_3:
    print("Es divisible por 3")

if es_div_5:
    print("Es divisible por 5")

if es_par and es_div_3 and es_div_5:
    print("¡Es divisible por 2, 3 y 5!")
```

---

## Ejercicio 5: Nota de Examen

### Problema

Calcula letra de calificación basada en porcentaje.

### Código Python

```python
porcentaje = float(input("Porcentaje (0-100): "))

if porcentaje >= 90:
    letra = "A"
elif porcentaje >= 80:
    letra = "B"
elif porcentaje >= 70:
    letra = "C"
elif porcentaje >= 60:
    letra = "D"
else:
    letra = "F"

print(f"Tu calificación: {letra}")
```

---

## Consejos para el Parcial

1. **Lee el problema completamente** antes de escribir código
2. **Diseña pseudocódigo primero** - claridad antes que código
3. **Identifica entrada y salida** - qué necesitas y qué entregas
4. **Prueba con valores específicos** - casos normales, límite, error
5. **Usa nombres descriptivos** - `edad` es mejor que `e`
6. **Comenta código complejo** - explica la lógica
7. **Verifica operadores** - `=` es asignación, `==` es comparación

---

## Preguntas Frecuentes para Examen

**P: ¿Cuál es la diferencia entre = y ==?**
A: `=` asigna valor, `==` compara.

**P: ¿Qué retorna `input()`?**
A: Siempre retorna una cadena (str), debe convertirse si necesitas número.

**P: ¿Cómo se usa `and` vs `or`?**
A: `and` requiere ambas verdaderas, `or` al menos una verdadera.

**P: ¿Cuál es el orden de precedencia?**
A: `**` → `*/%` → `+-` → comparaciones → `not` → `and` → `or`

---

## Mini Quiz de Repaso

### Pregunta 1
¿Cuál es el resultado?
```python
resultado = 5 + 3 * 2
```
A) 16  B) 11  C) 13  D) 8

**Respuesta: B) 11** (3*2=6, 5+6=11)

### Pregunta 2
¿Cuál es el tipo?
```python
x = int(input("Número: "))
```
A) str  B) int  C) float  D) bool

**Respuesta: B) int**

### Pregunta 3
¿Verdadero o Falso?
```python
(5 > 3) and (2 < 1)
```
A) True  B) False

**Respuesta: B) False** (True and False = False)

---

## Próxima Semana

**Semana 5: Programación Secuencial**
- Problemas del mundo real
- Metodología de resolución
- Casos prácticos

