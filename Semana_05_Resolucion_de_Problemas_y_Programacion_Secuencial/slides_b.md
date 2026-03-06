# Diapositivas: Problemas Secuenciales

## Diapositiva 1: Título
**Implementación de Soluciones Secuenciales**
- Universidad Da Vinci de Guatemala
- Fundamentos de Programación 1
- Semana 5, Clase B

---

## Diapositiva 2: Patrón Secuencial
```
Entrada
   ↓
Proceso
   ↓
Salida
```

---

## Diapositiva 3: Caso 1 - Área
```python
base = float(input("Base: "))
altura = float(input("Altura: "))
area = base * altura
print(f"Área: {area:.2f}")
```

---

## Diapositiva 4: Caso 2 - Conversor
```python
dolares = float(input("Dólares: "))
quetzales = dolares * 7.50
print(f"Quetzales: Q{quetzales:.2f}")
```

---

## Diapositiva 5: Caso 3 - Salario
```python
horas = float(input("Horas: "))
tarifa = float(input("Tarifa: "))

bruto = horas * tarifa
impuesto = bruto * 0.15
neto = bruto - impuesto

print(f"Neto: Q{neto:.2f}")
```

---

## Diapositiva 6: Caso 4 - Distancia
```python
velocidad = float(input("Velocidad: "))
tiempo = float(input("Tiempo: "))
distancia = velocidad * tiempo
print(f"Distancia: {distancia:.2f}")
```

---

## Diapositiva 7: Caso 5 - Volumen
```python
import math

radio = float(input("Radio: "))
volumen = (4/3) * math.pi * (radio ** 3)
print(f"Volumen: {volumen:.2f}")
```

---

## Diapositiva 8: Elementos Clave
```
✓ Entrada clara
✓ Fórmula correcta
✓ Salida formateada
✓ Unidades especificadas
```

---

## Diapositiva 9: Metodología Polya
```
1. Entender
2. Diseñar
3. Ejecutar
4. Verificar
```

---

## Diapositiva 10: Próxima Semana
**Condicionales: if, elif, else**

