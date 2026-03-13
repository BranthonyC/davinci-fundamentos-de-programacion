# Estructuras Condicionales Anidadas

## Decisiones Complejas

```python
if cumple_norma:
    if es_seguro:
        print("Aprobado")
    else:
        print("Revisar seguridad")
else:
    print("No cumple norma")
```

---

## Ejemplo: Selector de Material

```python
tipo = input("¿Columna, viga o losa? ").lower()

if tipo == "columna":
    f_c_min = 210
    razon = "Carga vertical"
elif tipo == "viga":
    f_c_min = 280
    razon = "Flexión"
elif tipo == "losa":
    f_c_min = 175
    razon = "Carga distribuida"
else:
    print("Tipo no reconocido")

print(f"f'c mínimo: {f_c_min}")
print(f"Razón: {razon}")
```

