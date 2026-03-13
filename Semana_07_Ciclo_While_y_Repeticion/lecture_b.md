# Ciclo While Avanzado: break y continue

## break: Salir del Ciclo

```python
while True:
    entrada = input("Enter (q para salir): ")
    
    if entrada == "q":
        break  # Sale del while
    
    print(f"Escribiste: {entrada}")
```

---

## continue: Saltar a Siguiente Iteración

```python
contador = 0
while contador < 10:
    contador = contador + 1
    
    if contador % 2 == 0:  # Si es par
        continue  # Salta a siguiente iteración
    
    print(contador)  # Solo imprime impares
```

---

## Ejemplo: Entrada con Validación

```python
while True:
    try:
        area = float(input("Área (m²): "))
        
        if area <= 0:
            print("Error: Área debe ser positiva")
            continue
        
        break
    except ValueError:
        print("Error: Ingresa un número")

print(f"Área válida: {area} m²")
```

