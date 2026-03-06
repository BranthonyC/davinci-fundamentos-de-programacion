# Diapositivas: Repaso de Conceptos Clave - Semana 09

## Diapositiva 1: Contenido del Curso
- **Semanas 1-2**: Variables, tipos de datos, input/output
- **Semanas 3-4**: Operadores, expresiones, precedencia
- **Semanas 5-6**: Condicionales (if, elif, else)
- **Semanas 7-8**: Bucles (while, for), break, continue

---

## Diapositiva 2: Variables y Tipos
```
Variable = Contenedor de datos en memoria

Tipos principales:
- int: 42, -5, 0
- float: 3.14, -2.5, 0.0
- str: "Hola", 'Python'
- bool: True, False
```

---

## Diapositiva 3: Operadores Aritméticos
```
+ suma           10 + 5 = 15
- resta          10 - 5 = 5
* multiplicación 10 * 5 = 50
/ división       10 / 5 = 2.0
// div entera    10 // 3 = 3
% módulo         10 % 3 = 1
** potencia      2 ** 3 = 8
```

---

## Diapositiva 4: Comparaciones y Lógica
```
== igual        5 == 5 → True
!= distinto     5 != 3 → True
< menor         3 < 5 → True
> mayor         5 > 3 → True
<= menor/igual  5 <= 5 → True

and (y)         True and True → True
or (o)          False or True → True
not (no)        not True → False
```

---

## Diapositiva 5: Condicionales (if/elif/else)
```python
if condición1:
    # código si condición1 es verdadera
elif condición2:
    # código si condición2 es verdadera
else:
    # código si ninguna es verdadera
```

---

## Diapositiva 6: Bucle While
```python
while condición:
    # código que se repite
    # mientras condición sea verdadera
    # actualiza la condición
```
Cuidado: evita bucles infinitos

---

## Diapositiva 7: Bucle For
```python
for variable in secuencia:
    # código que se repite
    # para cada elemento

for i in range(5):  # i = 0, 1, 2, 3, 4
    print(i)
```

---

## Diapositiva 8: Palabras Clave de Control
```
break     - sale del bucle inmediatamente
continue  - salta a la siguiente iteración
pass      - no hace nada (placeholder)
```

---

## Diapositiva 9: Input/Output
```python
nombre = input("¿Cuál es tu nombre? ")
print(f"Hola, {nombre}!")

numero = int(input("Ingresa un número: "))
print(f"Número * 2 = {numero * 2}")
```

---

## Diapositiva 10: Resumen - Estructuras Principales
1. **Secuencia**: instrucciones una tras otra
2. **Selección**: decidir qué hacer (if/elif/else)
3. **Repetición**: hacer algo múltiples veces (for/while)

Combina estas para resolver cualquier problema.

