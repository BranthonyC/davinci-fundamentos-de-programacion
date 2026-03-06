# Diapositivas: Booleanos y Operadores Lógicos

## Diapositiva 1: Título
**Booleanos, Operadores de Comparación y Lógica**
- Universidad Da Vinci de Guatemala
- Fundamentos de Programación 1
- Semana 4, Clase A

---

## Diapositiva 2: Tipo bool
```
True   (verdadero)
False  (falso)

type(True)  → <class 'bool'>
```

---

## Diapositiva 3: Operadores de Comparación
```
==  Igual a
!=  No igual
<   Menor que
>   Mayor que
<=  Menor o igual
>=  Mayor o igual
```

---

## Diapositiva 4: Comparación - Ejemplos
```
5 == 5     → True
5 != 3     → True
5 < 10     → True
5 > 3      → True
5 <= 5     → True
5 >= 3     → True
```

---

## Diapositiva 5: = vs ==
```
= (ASIGNACIÓN)
x = 5     (guarda 5 en x)

== (COMPARACIÓN)
x == 5    (pregunta: ¿x es igual a 5?)

¡NO LOS CONFUNDAS!
```

---

## Diapositiva 6: AND (Y)
```
AMBAS deben ser verdaderas

True and True   → True
True and False  → False
False and True  → False
False and False → False

Ejemplo:
(edad >= 18) and (tiene_licencia)
```

---

## Diapositiva 7: OR (O)
```
AL MENOS una debe ser verdadera

True or True    → True
True or False   → True
False or True   → True
False or False  → False

Ejemplo:
(es_fin_semana) or (es_festivo)
```

---

## Diapositiva 8: NOT (NO)
```
INVIERTE el valor

not True   → False
not False  → True

Ejemplo:
not (edad < 18)  →  ¿No es menor de edad?
```

---

## Diapositiva 9: Precedencia (Repaso)
```
1. Comparación (<, >, ==, !=)
2. not
3. and
4. or

Usa paréntesis para claridad
```

---

## Diapositiva 10: Ejemplo Práctico
```python
edad = 25
tiene_id = True

puede_entrar = (edad >= 18) and tiene_id

if puede_entrar:
    print("Bienvenido")
```

