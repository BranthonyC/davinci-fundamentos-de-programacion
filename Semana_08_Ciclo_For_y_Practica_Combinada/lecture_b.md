# Ciclo For Avanzado: Listas y Filtrado

## Iterar sobre Lista

```python
materiales = ["Ladrillo", "Arena", "Cemento"]

for material in materiales:
    print(material)
```

---

## Diccionarios

```python
materiales = {
    "ladrillo": 3.50,
    "arena": 100,
    "cemento": 85
}

for nombre, precio in materiales.items():
    print(f"{nombre}: {precio}")
```

---

## Filtrado con For e if

```python
costos = [100, 500, 50, 1000, 200, 3000]

print("Costos mayores a Q500:")
for costo in costos:
    if costo > 500:
        print(f"  Q {costo:,.2f}")
```

---

## Tabla de Referencia

```python
print("TABLA: Costo de Acero por Longitud")
print("-" * 50)

for longitud in range(5, 21, 5):
    peso = longitud * 25  # kg aproximado
    costo = peso * 20  # Q 20/kg
    print(f"{longitud}m: {peso:>4}kg = Q {costo:>6,.2f}")
```

