# Clase B: Condicionales Avanzados y Aplicaciones Prácticas

## Condicionales Anidados Mejorados

### Problema: Tarifa de Cine

```python
edad = 25
es_estudiante = True

if edad < 12:
    tarifa = 5
elif edad < 18:
    tarifa = 7
elif es_estudiante:
    tarifa = 8
else:
    tarifa = 10

print(f"Tarifa: Q{tarifa}")
```

---

## match-case (Python 3.10+)

Una alternativa moderna a if-elif-else:

```python
# Ejemplo: Sistema de menú

print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")

opcion = input("Elige opción: ")

match opcion:
    case "1":
        print("Suma seleccionada")
    case "2":
        print("Resta seleccionada")
    case "3":
        print("Multiplicación seleccionada")
    case "4":
        print("División seleccionada")
    case _:
        print("Opción inválida")
```

---

## Problema Práctico 1: Validación de Contraseña

```python
contraseña = input("Ingresa contraseña: ")
tiene_largo = len(contraseña) >= 8
tiene_numero = any(c.isdigit() for c in contraseña)
tiene_mayuscula = any(c.isupper() for c in contraseña)

if tiene_largo and tiene_numero and tiene_mayuscula:
    print("Contraseña fuerte")
elif tiene_largo and tiene_numero:
    print("Contraseña media")
else:
    print("Contraseña débil")
```

---

## Problema Práctico 2: Descuento en Tienda

```python
monto = float(input("Monto de compra: Q"))
es_cliente_frecuente = input("¿Cliente frecuente? (s/n): ") == "s"

if monto >= 500 and es_cliente_frecuente:
    descuento = 0.20  # 20%
elif monto >= 500:
    descuento = 0.15  # 15%
elif es_cliente_frecuente:
    descuento = 0.10  # 10%
else:
    descuento = 0     # 0%

monto_final = monto * (1 - descuento)
print(f"Total: Q{monto_final:.2f}")
```

---

## Problema Práctico 3: Número Perfecto

```python
numero = int(input("Número: "))

if numero < 0:
    print("Debe ser positivo")
elif numero == 0:
    print("Es cero")
elif numero % 2 == 0:
    print("Es par")
else:
    print("Es impar")
```

---

## Tabla de Verdad - Referencia Rápida

```
AND:
T and T = T
T and F = F
F and T = F
F and F = F

OR:
T or T = T
T or F = T
F or T = T
F or F = F

NOT:
not T = F
not F = T
```

---

## Ejercicios Propuestos

1. Programa que determina si es triángulo válido
2. Programa que califica letra basada en porcentaje
3. Programa que determina estación del año por mes

