# Reto Clase A - Semana 8 - Las Tablas de Multiplicar

## Descripción

Construir tablas de multiplicar:
1. Tabla de un número
2. Tablas del 1 al 10
3. Con formato bonito

Aprenderemos for loops y anidamiento.

## Solución

```python
# Tabla del 5
print("Tabla del 5:")
for i in range(1, 11):
    resultado = 5 * i
    print(f"  5 × {i} = {resultado}")

# Todas las tablas
print("\nTodas las tablas (1-10):")
for tabla in range(1, 11):
    print(f"\nTabla del {tabla}:")
    for multiplicador in range(1, 11):
        print(f"  {tabla} × {multiplicador} = {tabla * multiplicador}")
```

