# Clase A: Metodología de Resolución de Problemas

## La Metodología de Polya

George Polya propuso 4 pasos para resolver problemas. Aplicaremos su método a la programación.

### Paso 1: Entender el Problema

Antes de escribir código:
- ¿Cuál es exactamente el problema?
- ¿Qué información tengo?
- ¿Cuál es el resultado deseado?
- ¿Hay restricciones?

**Ejemplo:** Programa que calcula el Índice de Masa Corporal
- Entrada: peso (kg), altura (m)
- Salida: IMC y categoría
- Restricción: valores positivos

### Paso 2: Diseñar un Plan

Crear una estrategia sin código:
- Identificar pasos principales
- Pseudocódigo
- Diagrama de flujo
- Descomposición del problema

### Paso 3: Ejecutar el Plan

Implementar en código Python siguiendo el plan:
- Escribir código limpio
- Seguir convenciones
- Comentar partes complejas

### Paso 4: Verificar/Revisar

Pruebas y validación:
- ¿Funciona correctamente?
- ¿Hay casos especiales?
- ¿Se puede mejorar?
- ¿Está bien documentado?

---

## Ejemplo Completo: Calculadora de IMC

### Paso 1: Entender

```
Entrada: Peso (kg), Altura (m)
Proceso: IMC = peso / (altura²)
Salida: Valor de IMC y categoría
```

### Paso 2: Diseño (Pseudocódigo)

```
ALGORITMO CalcularIMC
  LEER peso, altura
  imc = peso / (altura * altura)
  
  SI imc < 18.5
    categoria = "Bajo peso"
  SINO SI imc < 25
    categoria = "Peso normal"
  SINO SI imc < 30
    categoria = "Sobrepeso"
  SINO
    categoria = "Obesidad"
  FIN SI
  
  ESCRIBIR imc, categoria
FIN
```

### Paso 3: Implementación (Python)

```python
# Entrada
peso = float(input("Peso (kg): "))
altura = float(input("Altura (m): "))

# Proceso
imc = peso / (altura ** 2)

# Lógica de categoría
if imc < 18.5:
    categoria = "Bajo peso"
elif imc < 25:
    categoria = "Peso normal"
elif imc < 30:
    categoria = "Sobrepeso"
else:
    categoria = "Obesidad"

# Salida
print(f"Tu IMC: {imc:.2f}")
print(f"Categoría: {categoria}")
```

### Paso 4: Verificación

Pruebas:
- IMC = 18: Bajo peso ✓
- IMC = 22: Peso normal ✓
- IMC = 28: Sobrepeso ✓
- IMC = 32: Obesidad ✓

---

## Programación Secuencial

Un programa **secuencial** ejecuta instrucciones una tras otra, sin saltos (if/while/for vienen después).

Características:
- Entrada → Proceso → Salida
- Sin condicionales
- Sin repeticiones
- Orden es importante

Ejemplos:
- Calculadora de área
- Conversor de unidades
- Cálculo de salario

---

## Pasos en la Práctica Diaria

1. **Antes de escribir:** Planifica 5-10 minutos
2. **Diseño:** Pseudocódigo o diagrama
3. **Código:** Traducir el diseño
4. **Prueba:** Varios casos
5. **Ajustes:** Si no funciona, vuelve al diseño

---

## Próxima Clase B

Aplicaremos la metodología a problemas del mundo real:
- Calculadora de salario
- Conversor de temperaturas
- Cálculo de área

