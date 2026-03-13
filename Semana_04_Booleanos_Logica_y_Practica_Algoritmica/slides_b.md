# Diapositivas: if/elif/else

---

## Diapositiva 1: if - Si es verdadero

```
if condicion:
    hacer esto
```

---

## Diapositiva 2: else - Si no es verdadero

```
if condicion:
    hacer A
else:
    hacer B
```

---

## Diapositiva 3: elif - Múltiples opciones

```
if condicion1:
    hacer A
elif condicion2:
    hacer B
elif condicion3:
    hacer C
else:
    hacer D
```

---

## Diapositiva 4: Ejemplo - Clasificar Suelo

```
IP < 15 → Arena
15 <= IP < 30 → Limo
IP >= 30 → Arcilla
```

---

## Diapositiva 5: Anidamiento

```
if A:
    if B:
        hacer esto
    else:
        hacer eso
else:
    hacer otra cosa
```

---

## Diapositiva 6: Indentación (IMPORTANTE)

```
CORRECTO:          INCORRECTO:
if x > 10:         if x > 10:
    print("ok")    print("ok")  ← Sin sangría
```

---

## Diapositiva 7: Condiciones Complejas

```
AND:  if A and B:
OR:   if A or B:
NOT:  if not A:
MIX:  if (A and B) or C:
```

---

## Diapositiva 8: Flujo de Decisión

```
inicio
  ↓
¿condición?
  / \
sí/  \no
 /    \
[A]   [B]
 \    /
  ↓  ↓
 fin
```

