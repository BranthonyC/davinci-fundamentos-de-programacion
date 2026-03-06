# Reto Clase A - Semana 7 - El Contador Humano

## Descripción

Contar en diferentes formas:
1. Contar del 1 al 10
2. Contar solo números pares
3. Contar regresivamente

Aprenderemos while loops.

## Solución

```python
# Forma 1: Contar del 1 al 10
print("Contando del 1 al 10:")
contador = 1
while contador <= 10:
    print(contador, end=" ")
    contador += 1
print()

# Forma 2: Solo pares
print("\nSolo pares:")
contador = 2
while contador <= 10:
    print(contador, end=" ")
    contador += 2
print()

# Forma 3: Regresivo
print("\nContando regresivamente:")
contador = 10
while contador >= 1:
    print(contador, end=" ")
    contador -= 1
print()
```

