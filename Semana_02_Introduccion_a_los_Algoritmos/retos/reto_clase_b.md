# Reto Clase B - Algoritmo del Cambio

## Tiempo estimado: 30 minutos
## Herramienta recomendada: Thonny, Python Tutor

## Descripción

En una tienda, el cajero necesita dar cambio. ¿Cuál es la forma más eficiente de hacerlo?

Si el cambio es $7 y tiene monedas de $5, $2 y $1:
- Forma 1: 1 de $5 + 1 de $2 = 2 monedas (eficiente)
- Forma 2: 7 de $1 = 7 monedas (ineficiente)

El algoritmo "greedy" (codicioso) elige la moneda más grande primero. ¿Siempre funciona?

Este es un problema clásico en Ciencia de la Computación.

## Guión para el Profesor (Live Coding)

### Paso 1: Plantea el problema
"Soy un cajero. Me piden cambio de $7. Tengo monedas de $5, $2, $1. ¿Cuántas monedas uso?"

### Paso 2: Dibuja un flowchart en Mermaid
Muestra la lógica: "¿Tengo monedas de $5? Si, uso una. Ahora queda $2..."

### Paso 3: Codifica la lógica básica
Crea variables para cantidad de cada moneda

### Paso 4: Usa un loop para dar cambio
Mientras el cambio sea mayor a 0, usa monedas

### Paso 5: Muestra el algoritmo completo
Imprime cuántas monedas de cada tipo se usan

### Paso 6: Prueba con diferentes cantidades
El usuario ingresa el cambio y el programa calcula

## Código Inicio (escribir esto primero en vivo)

```python
# CLASE EN VIVO - Semana 2, Clase B
# Tema: Algoritmo del Cambio (Algoritmo Greedy)
# Herramienta: Thonny o Python Tutor

print("=" * 60)
print("ALGORITMO DEL CAMBIO")
print("=" * 60 + "\n")

# Dinero disponible para dar cambio
cambio_total = 7  # El cliente necesita $7 de cambio

# Monedas disponibles (de mayor a menor valor)
moneda_5 = 5
moneda_2 = 2
moneda_1 = 1

print(f"Cambio a dar: ${cambio_total}")
print(f"Monedas disponibles: ${moneda_5}, ${moneda_2}, ${moneda_1}\n")

# Contar cuántas monedas de cada tipo
cantidad_5 = 0
cantidad_2 = 0
cantidad_1 = 0

# Algoritmo greedy: usar la moneda más grande primero
# ¿Puedo dar monedas de $5?
cantidad_5 = cambio_total // moneda_5  # División entera
cambio_total = cambio_total % moneda_5  # Resto

print(f"Monedas de $5: {cantidad_5}")
print(f"Cambio restante: ${cambio_total}")
```

## Solución Esperada

```python
# CLASE EN VIVO - Semana 2, Clase B
# Tema: Algoritmo del Cambio (Algoritmo Greedy)
# Herramienta: Thonny o Python Tutor

print("=" * 60)
print("ALGORITMO DEL CAMBIO")
print("=" * 60 + "\n")

# === PASO 1: Definir el problema ===
cambio_requerido = 7  # Dólares que necesitamos cambiar

print(f"Cambio a dar: ${cambio_requerido}")
print("\nMonedas disponibles:")
print("  - Monedas de $5")
print("  - Monedas de $2")
print("  - Monedas de $1")

# === PASO 2: Definir variables para contar ===
cantidad_5 = 0
cantidad_2 = 0
cantidad_1 = 0

# === PASO 3: Algoritmo Greedy (codicioso) ===
# La idea: usa siempre la moneda más grande primero

resto = cambio_requerido

# ¿Cuántas monedas de $5 puedo usar?
cantidad_5 = resto // 5  # División entera
resto = resto % 5  # Resto después de usar monedas de $5

# ¿Cuántas monedas de $2 puedo usar?
cantidad_2 = resto // 2
resto = resto % 2

# ¿Cuántas monedas de $1 puedo usar?
cantidad_1 = resto // 1  # Esto siempre será el resto

# === PASO 4: Mostrar resultado ===
print("\n" + "=" * 60)
print("RESULTADO:")
print("=" * 60)
print(f"\nPara dar ${cambio_requerido}:")
print(f"  - {cantidad_5} monedas de $5")
print(f"  - {cantidad_2} monedas de $2")
print(f"  - {cantidad_1} monedas de $1")

monedas_totales = cantidad_5 + cantidad_2 + cantidad_1
valor_total = (cantidad_5 * 5) + (cantidad_2 * 2) + (cantidad_1 * 1)

print(f"\nTotal: {monedas_totales} monedas")
print(f"Valor verificación: ${valor_total}")

# === PASO 5: Hacer que sea interactivo ===
print("\n" + "=" * 60)
print("AHORA PRUEBA CON TU PROPIO CAMBIO")
print("=" * 60 + "\n")

entrada = input("¿Cuánto cambio necesitas dar? $")
cambio_usuario = int(entrada)

# Reutilizar el algoritmo
cantidad_5 = cambio_usuario // 5
resto = cambio_usuario % 5

cantidad_2 = resto // 2
resto = resto % 2

cantidad_1 = resto

print(f"\nPara ${cambio_usuario}:")
print(f"  - {cantidad_5} monedas de $5")
print(f"  - {cantidad_2} monedas de $2")
print(f"  - {cantidad_1} monedas de $1")

total_monedas = cantidad_5 + cantidad_2 + cantidad_1
print(f"\nTotal: {total_monedas} monedas")

# === PASO 6: Mostrar la eficiencia ===
print("\n" + "=" * 60)
print("COMPARACIÓN DE EFICIENCIA")
print("=" * 60)

# Si usáramos solo monedas de $1
monedas_ineficiente = cambio_usuario
print(f"\nSi usáramos solo monedas de $1: {monedas_ineficiente} monedas")
print(f"Con algoritmo greedy: {total_monedas} monedas")
print(f"Mejora: {monedas_ineficiente - total_monedas} monedas menos")

eficiencia = ((monedas_ineficiente - total_monedas) / monedas_ineficiente) * 100
print(f"Eficiencia: {eficiencia:.1f}% más eficiente")

# === PASO 7: Crear una función reutilizable ===
print("\n" + "=" * 60)
print("FUNCIÓN REUTILIZABLE")
print("=" * 60 + "\n")

def calcular_cambio(monto):
    """
    Calcula la cantidad de monedas para dar cambio.
    Usa algoritmo greedy (monedas más grandes primero).
    
    Parámetro: monto (cantidad en dólares)
    Retorna: diccionario con cantidad de cada moneda
    """
    
    resto = monto
    
    cantidad_5 = resto // 5
    resto = resto % 5
    
    cantidad_2 = resto // 2
    resto = resto % 2
    
    cantidad_1 = resto
    
    return {
        "monedas_5": cantidad_5,
        "monedas_2": cantidad_2,
        "monedas_1": cantidad_1,
        "total": cantidad_5 + cantidad_2 + cantidad_1
    }

# Probar la función
montos_prueba = [7, 13, 25, 42]

print("Pruebas del algoritmo:")
for monto in montos_prueba:
    resultado = calcular_cambio(monto)
    print(f"\n${monto}: {resultado['monedas_5']}×$5 + {resultado['monedas_2']}×$2 + {resultado['monedas_1']}×$1 = {resultado['total']} monedas")
```

## Preguntas para la Clase

1. **¿Por qué usamos monedas de mayor valor primero?**
   - Respuesta esperada: Para minimizar la cantidad total de monedas. Es el enfoque "greedy" o "codicioso".

2. **¿El algoritmo greedy SIEMPRE funciona para cualquier sistema de monedas?**
   - Respuesta esperada: No, solo funciona para ciertos sistemas de monedas. En otros puede no ser óptimo.

3. **Si el sistema tuviera monedas de $5, $3, $1, ¿funcionaría greedy?**
   - Ejemplo: Cambio de $6. Greedy da: 1×$5 + 1×$1 = 2 monedas. Óptimo sería: 2×$3 = 2 monedas (mismo), pero para $4 greedy fallaría.

4. **¿Cuál es la diferencia entre // y %?**
   - Respuesta esperada: // es división entera (da solo la parte entera), % es módulo (da el resto).

5. **¿Cómo verificarías que tu programa es correcto?**
   - Respuesta esperada: Comprobando que el total de dinero coincida: cantidad_5*5 + cantidad_2*2 + cantidad_1*1 = cambio_requerido.

## Variación Avanzada (si hay tiempo)

```python
# Comparar diferentes sistemas de monedas

def cambio_greedy(monto, monedas):
    """Calcula cambio usando algoritmo greedy con monedas personalizadas"""
    resultado = {}
    resto = monto
    
    for valor in sorted(monedas, reverse=True):
        cantidad = resto // valor
        if cantidad > 0:
            resultado[valor] = cantidad
        resto = resto % valor
    
    return resultado, sum(resultado.values())

# Sistemas diferentes
monedas_estandar = [5, 2, 1]
monedas_problematica = [5, 3, 1]

cambio = 6

print(f"Cambio: ${cambio}")
print("\nSistema estándar (5, 2, 1):")
resultado1, total1 = cambio_greedy(cambio, monedas_estandar)
print(f"  {resultado1} = {total1} monedas")

print("\nSistema problemático (5, 3, 1):")
resultado2, total2 = cambio_greedy(cambio, monedas_problematica)
print(f"  {resultado2} = {total2} monedas")

print("\nObservación: El algoritmo greedy no siempre da la solución ÓPTIMA")
```

