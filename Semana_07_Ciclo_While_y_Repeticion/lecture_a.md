# Ciclo While: Repetir Mientras Sea Verdadero

## Concepto

Repite un bloque de código MIENTRAS una condición sea verdadera.

```python
while condicion:
    # código que se repite
```

---

## Ejemplo Simple

```python
contador = 0
while contador < 5:
    print(f"Contador: {contador}")
    contador = contador + 1
```

**Output:**
```
Contador: 0
Contador: 1
Contador: 2
Contador: 3
Contador: 4
```

---

## Aplicación Ingenieril: Acumulador de Costos

```python
total = 0
while True:
    precio = float(input("Precio (0 para terminar): "))
    
    if precio == 0:
        break  # Salir del ciclo
    
    total = total + precio

print(f"Total: Q {total:,.2f}")
```

---

## Validación de Entrada

```python
while True:
    diametro = float(input("Diámetro (m): "))
    
    if diametro > 0:  # Solo acepta positivos
        break  # Sale si es válido
    
    print("Error: Diámetro debe ser positivo")

print(f"Diámetro válido: {diametro} m")
```

---

## Acumulador y Contador

```python
# Verificar N muestras de concreto
contador = 0
aprobadas = 0

while contador < 3:
    f_c = float(input(f"Muestra {contador+1}, f'c: "))
    
    if f_c >= 210:
        aprobadas = aprobadas + 1
    
    contador = contador + 1

print(f"Aprobadas: {aprobadas} de 3")
```

