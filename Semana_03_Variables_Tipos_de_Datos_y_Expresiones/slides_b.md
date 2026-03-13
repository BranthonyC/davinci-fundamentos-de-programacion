# Diapositivas: Expresiones e input()

---

## Diapositiva 1: ¿Qué es una Expresión?

### Una combinación de variables y operadores

```python
area = ancho * largo          # Expresión aritmética
cumple = f_c >= 210           # Expresión booleana
mensaje = "Edificio " + nombre  # Expresión de texto
```

---

## Diapositiva 2: input() - Datos del Usuario

```python
nombre = input("¿Tu nombre? ")
# Usuario escribe: Carlos
# nombre = "Carlos"
```

**Importante:** input() SIEMPRE devuelve texto (str)

---

## Diapositiva 3: Conversión (Casting)

```
input() devuelve:  str
Convertir a:       int/float
Método:            int() / float()

numero = int(input("Número: "))
         ↑   ↑     ↑
      convertir input al número
```

---

## Diapositiva 4: Ejemplo - Presupuesto

```python
cantidad = int(input("¿Cuántos? "))
precio_unitario = float(input("Precio cada uno? "))
total = cantidad * precio_unitario
print(f"Total: Q {total:,.2f}")
```

---

## Diapositiva 5: f-strings - Formato Bonito

### Sin formato:
```
Precio: 3500.5
```

### Con formato:
```
Precio: Q 3,500.50
```

---

## Diapositiva 6: Opciones de Formato

```
{x}            → 3500.5
{x:.2f}        → 3500.50
{x:,.2f}       → 3,500.50  ← Lo más común
{x:>10}        → ........3500 (alineado)
```

---

## Diapositiva 7: Cálculos Comunes

```
Área:          area = largo * ancho
Volumen:       volumen = area * altura
Presupuesto:   total = cantidad * precio
Conversión:    metros = pies * 0.3048
Factor seguridad: fs = capacidad / carga
```

---

## Diapositiva 8: Flujo del Programa

```
INPUT           PROCESO         OUTPUT
(usuario)       (cálculo)       (resultado)

Ancho: 10  →    area = 10*15  →  Área: 150 m²
Largo: 15  →                   →
Precio: 3500 → total = 150*3500 → Total: Q525,000
```

