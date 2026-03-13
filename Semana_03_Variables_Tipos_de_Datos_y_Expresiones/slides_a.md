# Diapositivas: Variables y Tipos de Datos

---

## Diapositiva 1: Variable = Carpeta Etiquetada

```
Sin variables:           Con variables:
10 * 15 = 150           ancho = 10
                        largo = 15
Difícil de leer          area = ancho * largo
No reutilizable         
                        Claro
                        Reutilizable
```

---

## Diapositiva 2: Tipos de Datos

```
int     → 5, 100, -30           (números enteros)
float   → 3.5, 10.25, -0.5      (números decimales)
str     → "Concreto", "210kg"   (texto)
bool    → True, False            (sí/no)
```

---

## Diapositiva 3: Ejemplos en Ingeniería

```
pisos = 5                    # int
diametro = 0.30              # float (metros)
proyecto = "Edificio Central" # str
cumple_norma = True          # bool
```

---

## Diapositiva 4: Operadores

```
Suma:     10 + 5 = 15
Resta:    10 - 5 = 5
Producto: 10 * 5 = 50
División: 10 / 5 = 2.0
Potencia: 2 ** 3 = 8
```

---

## Diapositiva 5: Prioridad de Operadores

```
1. ( )
2. **
3. *, /
4. +, -

Ejemplo:
2 + 3 * 4 = ?
Primero: 3 * 4 = 12
Luego: 2 + 12 = 14
```

---

## Diapositiva 6: Conversión de Tipos

```
"100" (texto)   → int("100") → 100 (número)
3.14 (decimal)  → int(3.14) → 3 (entero)
100 (número)    → str(100) → "100" (texto)
```

---

## Diapositiva 7: input() - Obtener Datos del Usuario

```python
edad = input("¿Cuántos años? ")
# Usuario escribe: 25
# edad = "25" (texto)

# Convertir:
edad = int(edad)  # Ahora edad = 25 (número)
```

---

## Diapositiva 8: f-strings - Formato Profesional

```
Sin formato:    3500.5
Con formato:    Q 3,500.50

print(f"Precio: {precio:,.2f} Q")
       ↑        ↑       ↑↑↑↑
       formato  variable .2f = 2 decimales
```

