# Diapositivas: Práctica y Preparación para Parcial

## Diapositiva 1: Título
**Práctica Algorítmica y Preparación para Primer Parcial**
- Universidad Da Vinci de Guatemala
- Fundamentos de Programación 1
- Semana 4, Clase B

---

## Diapositiva 2: Resumen Semanas 1-4
```
Semana 1: Hardware, Software, Lenguajes
Semana 2: Algoritmos, Pseudocódigo
Semana 3: Variables, Tipos, Expresiones, Input/Output
Semana 4: Booleanos, Operadores Lógicos
```

---

## Diapositiva 3: Ejercicio 1 - Mayor de 3
```python
a = int(input("Número 1: "))
b = int(input("Número 2: "))
c = int(input("Número 3: "))

mayor = a
if b > mayor: mayor = b
if c > mayor: mayor = c

print(f"Mayor: {mayor}")
```

---

## Diapositiva 4: Ejercicio 2 - Rango de Edad
```python
edad = int(input("Edad: "))

puede_entrar = (edad >= 18) and (edad <= 65)

if puede_entrar:
    print("Puedes entrar")
else:
    print("No puedes entrar")
```

---

## Diapositiva 5: Ejercicio 3 - Categoría IMC
```python
peso = float(input("Peso: "))
altura = float(input("Altura: "))

imc = peso / (altura ** 2)

if imc < 18.5:
    print("Bajo peso")
elif imc < 25:
    print("Normal")
elif imc < 30:
    print("Sobrepeso")
else:
    print("Obesidad")
```

---

## Diapositiva 6: Ejercicio 4 - Divisibilidad
```python
n = int(input("Número: "))

if n % 2 == 0:
    print("Divisible por 2")
if n % 3 == 0:
    print("Divisible por 3")
```

---

## Diapositiva 7: Ejercicio 5 - Calificación
```python
pct = float(input("Porcentaje: "))

if pct >= 90: letra = "A"
elif pct >= 80: letra = "B"
elif pct >= 70: letra = "C"
elif pct >= 60: letra = "D"
else: letra = "F"

print(f"Calificación: {letra}")
```

---

## Diapositiva 8: Consejos para Parcial
```
✓ Lee completo el problema
✓ Diseña pseudocódigo
✓ Prueba con varios valores
✓ Usa nombres claros
✓ Comenta código complejo
✓ = es asignación, == es comparación
✓ input() retorna cadena
```

---

## Diapositiva 9: Errores Comunes
```
❌ if x = 5:        (asignación, debe ser ==)
❌ input("Edad")    (retorna cadena, no número)
❌ "hola" + 5       (no puedes sumar cadena + número)
❌ True, False      (mayúsculas iniciales)
```

---

## Diapositiva 10: Próxima Semana
**Programación Secuencial**
- Metodología Polya
- Problemas del mundo real
- Casos prácticos

