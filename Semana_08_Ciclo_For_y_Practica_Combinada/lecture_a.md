# Ciclo For: Repetir N Veces

## Concepto

Repite un bloque un número específico de veces.

```python
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4
```

---

## range(): Generar Números

```python
range(5)         # 0, 1, 2, 3, 4
range(1, 5)      # 1, 2, 3, 4
range(0, 10, 2)  # 0, 2, 4, 6, 8
```

---

## Ejemplo: Tabla de Vigas

```python
print("TABLA DE VIGAS (L × W, concreto 2400 kg/m³)")
print("-" * 50)

for largo in range(3, 11):  # 3 a 10 metros
    volumen = largo * 0.25 * 0.35
    peso = volumen * 2400
    print(f"{largo}m: {peso:>8.0f} kg")
```

---

## Acumulador con For

```python
areas = [100, 150, 200, 250]
costo_m2 = 3500
total = 0

for area in areas:
    costo = area * costo_m2
    total += costo

print(f"Costo total: Q {total:,.2f}")
```

---

## For con if

```python
for diametro in [0.25, 0.30, 0.35, 0.40]:
    area = 3.1416 * (diametro/2)**2
    
    if area > 0.08:
        print(f"{diametro}m: Grande")
    else:
        print(f"{diametro}m: Pequeña")
```

