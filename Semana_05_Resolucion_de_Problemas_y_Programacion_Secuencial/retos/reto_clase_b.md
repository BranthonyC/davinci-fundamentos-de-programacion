# Reto Clase B - Semana 5 - Calculadora IMC en Vivo

## Tiempo estimado: 30 minutos
## Herramienta recomendada: Thonny, Python Tutor

## Descripción

Construiremos un programa COMPLETO desde cero:
1. Pedir peso y altura
2. Calcular IMC = peso / (altura ^ 2)
3. Clasificar resultado
4. Dar recomendación

Este reto combina todo lo aprendido: variables, matemáticas, condicionales.

## Solución Esperada

```python
print("=" * 50)
print("CALCULADORA DE IMC")
print("=" * 50)

nombre = input("\n¿Tu nombre? ")
peso = float(input("¿Tu peso en kg? "))
altura = float(input("¿Tu altura en metros? "))

imc = peso / (altura ** 2)

print(f"\nIMC de {nombre}: {imc:.2f}")

if imc < 18.5:
    categoria = "Bajo peso"
elif imc < 25:
    categoria = "Peso normal"
elif imc < 30:
    categoria = "Sobrepeso"
else:
    categoria = "Obesidad"

print(f"Categoría: {categoria}")

if imc < 18.5:
    print("Recomendación: Consulta a un nutricionista")
elif imc >= 30:
    print("Recomendación: Considera aumentar actividad física")
else:
    print("Recomendación: ¡Sigue así!")
```

