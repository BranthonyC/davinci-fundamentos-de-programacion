# Clase B: Soluciones Secuenciales - Casos Prácticos

## Caso 1: Calculadora de Área de Rectángulo

### Metodología

**Paso 1: Entender**
- Entrada: base y altura
- Proceso: área = base × altura
- Salida: área

**Paso 2: Diseño**
```
LEER base, altura
area = base * altura
ESCRIBIR area
```

**Paso 3: Código**
```python
base = float(input("Base (m): "))
altura = float(input("Altura (m): "))
area = base * altura
print(f"Área: {area:.2f} m²")
```

---

## Caso 2: Conversor de Moneda

### Problema

Convierte dólares a quetzales (Q 7.50 por dólar).

### Solución

```python
cantidad_dolares = float(input("Dólares: $"))
tasa = 7.50
cantidad_quetzales = cantidad_dolares * tasa

print(f"${cantidad_dolares} = Q{cantidad_quetzales:.2f}")
```

---

## Caso 3: Calculadora de Salario

### Problema

Calcula salario bruto, deducciones e impuestos.

### Solución

```python
# Entrada
horas_trabajadas = float(input("Horas trabajadas: "))
tarifa_horaria = float(input("Tarifa por hora: Q"))

# Proceso
salario_bruto = horas_trabajadas * tarifa_horaria
impuesto = salario_bruto * 0.15  # 15%
seguro = salario_bruto * 0.10    # 10%
deducciones = impuesto + seguro

salario_neto = salario_bruto - deducciones

# Salida
print(f"Salario bruto: Q{salario_bruto:.2f}")
print(f"Impuesto: Q{impuesto:.2f}")
print(f"Seguro: Q{seguro:.2f}")
print(f"Deducciones: Q{deducciones:.2f}")
print(f"Salario neto: Q{salario_neto:.2f}")
```

---

## Caso 4: Cálculo de Distancia

### Problema

Calcula distancia recorrida: distancia = velocidad × tiempo

### Solución

```python
velocidad = float(input("Velocidad (km/h): "))
tiempo = float(input("Tiempo (horas): "))

distancia = velocidad * tiempo

print(f"Distancia recorrida: {distancia:.2f} km")
```

---

## Caso 5: Volumen de una Esfera

### Problema

Calcula volumen de una esfera: V = (4/3) × π × r³

### Solución

```python
import math

radio = float(input("Radio (m): "))

volumen = (4/3) * math.pi * (radio ** 3)

print(f"Volumen: {volumen:.2f} m³")
```

---

## Resumen: Patrón Secuencial

**Siempre sigue este patrón:**

1. **Obtener entrada** (input)
2. **Realizar cálculos** (proceso)
3. **Mostrar resultado** (output)

**Eso es todo para programas secuenciales.**

