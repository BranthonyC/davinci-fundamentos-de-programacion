# Diapositivas: Booleanos y Lógica

---

## Diapositiva 1: Verdadero o Falso

```
Bool = True o False

En ingeniería:
¿Cumple? SÍ/NO
¿Seguro? SÍ/NO
¿Aprobado? SÍ/NO
```

---

## Diapositiva 2: Operadores de Comparación

```
== igualdad:     10 == 10 → True
!= desigualdad:  10 != 5 → True
>  mayor:        10 > 5 → True
<  menor:        5 < 10 → True
>= mayor/igual:  10 >= 10 → True
<= menor/igual:  5 <= 10 → True
```

---

## Diapositiva 3: Ejemplo - Verificar Concreto

```
f'c = 215 kg/cm²
norma = 210 kg/cm²

¿215 >= 210?  → True → APROBADO
```

---

## Diapositiva 4: Operador AND (y)

```
Ambas DEBEN ser verdaderas

carga_ok = True
factor_ok = True

es_seguro = carga_ok AND factor_ok
           = True AND True
           = True
```

---

## Diapositiva 5: Operador OR (o)

```
AL MENOS UNA debe ser verdadera

f'c == 210  → False
f'c == 280  → True

aceptable = False OR True = True
```

---

## Diapositiva 6: Operador NOT (no)

```
Invierte la condición

aprobado = True
rechazado = NOT True = False
```

---

## Diapositiva 7: Tabla de Verdad

```
A | B | A AND B | A OR B | NOT A
T | T |    T    |   T    |  F
T | F |    F    |   T    |  F
F | T |    F    |   T    |  T
F | F |    F    |   F    |  T
```

---

## Diapositiva 8: Aplicación en Ingeniería

```
¿Es seguro construir?

seguro = cumple_norma AND no_hay_riesgo_sísmico AND presupuesto_ok

Si TODAS son True → CONSTRUIR
Si ALGUNA es False → REVISAR
```

