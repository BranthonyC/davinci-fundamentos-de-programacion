# Diapositivas: Expresiones Aritméticas y F-Strings

## Diapositiva 1: Título
**Expresiones Aritméticas, Entrada/Salida y F-Strings**
- Universidad Da Vinci de Guatemala
- Fundamentos de Programación 1
- Semana 3, Clase B

---

## Diapositiva 2: Operadores Aritméticos
```
+ Suma
- Resta
* Multiplicación
/ División (decimal)
// División entera
%  Módulo (residuo)
** Potencia
```

---

## Diapositiva 3: Ejemplos de Operadores
```
5 + 3 = 8
5 - 3 = 2
5 * 3 = 15
5 / 2 = 2.5
5 // 2 = 2
5 % 2 = 1
2 ** 3 = 8
```

---

## Diapositiva 4: Precedencia
```
Orden (del mayor al menor):

1. **          (potencia)
2. *, /, %, // (multiplicación, división, módulo)
3. +, -        (suma, resta)

Sin paréntesis: 2 + 3 * 4 = 14
Con paréntesis: (2 + 3) * 4 = 20
```

---

## Diapositiva 5: Función input()
```
edad = input("¿Edad? ")

IMPORTANTE:
- Siempre retorna una CADENA
- Si necesitas número, convertir:

edad = int(input("¿Edad? "))
altura = float(input("¿Altura? "))
```

---

## Diapositiva 6: Función print()
```
print("Hola")
print("A", "B", sep="-")  → A-B
print("X", end="")        → sin salto línea
```

---

## Diapositiva 7: F-Strings - Básico
```
nombre = "Juan"
edad = 25

print(f"Hola {nombre}, tienes {edad} años")

→ Hola Juan, tienes 25 años
```

---

## Diapositiva 8: F-Strings - Con Expresiones
```
a = 5
b = 3

print(f"{a} + {b} = {a + b}")
→ 5 + 3 = 8

print(f"Área: {5 * 3}")
→ Área: 15
```

---

## Diapositiva 9: F-Strings - Formateo de Números
```
precio = 99.999999

{precio:.2f}  →  99.99
{100.7:.0f}   →  101
{nombre:>10}  →  alineado derecha
{nombre:<10}  →  alineado izquierda
```

---

## Diapositiva 10: Ejemplo Práctico
```python
nombre = input("Nombre: ")
peso = float(input("Peso (kg): "))
altura = float(input("Altura (m): "))

imc = peso / (altura ** 2)

print(f"Tu IMC es: {imc:.2f}")
```

