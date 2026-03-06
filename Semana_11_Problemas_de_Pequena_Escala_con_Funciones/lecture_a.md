# Clase A: Problemas de Pequeña Escala con Funciones - Semana 11

## Pensamiento Modular

Ahora que dominas las funciones, aprenderemos a usar el **pensamiento modular**: dividir problemas grandes en funciones pequeñas y manejables.

### ¿Qué es Modularidad?

Modularidad significa dividir un problema en partes independientes (módulos/funciones) que:
- Cada una hace UNA cosa bien
- Pueden reutilizarse
- Son fáciles de probar
- Son fáciles de entender

### Ejemplo: Sistema de Calificaciones Estudiantil

En lugar de un programa monolítico, dividimos en funciones:

```python
def obtener_calificaciones():
    """Pide calificaciones al usuario"""
    cal1 = float(input("Calificación 1: "))
    cal2 = float(input("Calificación 2: "))
    cal3 = float(input("Calificación 3: "))
    return cal1, cal2, cal3

def calcular_promedio(cal1, cal2, cal3):
    """Calcula el promedio"""
    return (cal1 + cal2 + cal3) / 3

def determinar_letra(promedio):
    """Convierte promedio a letra"""
    if promedio >= 90:
        return "A"
    elif promedio >= 80:
        return "B"
    elif promedio >= 70:
        return "C"
    elif promedio >= 60:
        return "D"
    else:
        return "F"

def es_aprobado(letra):
    """Verifica si el estudiante aprobó"""
    return letra != "F"

def mostrar_resultado(promedio, letra, aprobado):
    """Muestra los resultados"""
    estado = "Aprobado" if aprobado else "Reprobado"
    print(f"\nPromedio: {promedio:.2f}")
    print(f"Calificación: {letra}")
    print(f"Estado: {estado}")

# Usar todas las funciones juntas
cal1, cal2, cal3 = obtener_calificaciones()
promedio = calcular_promedio(cal1, cal2, cal3)
letra = determinar_letra(promedio)
aprobado = es_aprobado(letra)
mostrar_resultado(promedio, letra, aprobado)
```

## Pasos para Resolver Problemas Modulares

### Paso 1: Entender el Problema
- ¿Qué necesito? (entrada)
- ¿Qué debo hacer? (procesamiento)
- ¿Qué debo entregar? (salida)

### Paso 2: Identificar Tareas Principales
Divide el problema en tareas independientes.

### Paso 3: Crear Funciones para Cada Tarea
Una función por tarea.

### Paso 4: Combinar las Funciones
Llama las funciones en el orden correcto.

### Paso 5: Probar Cada Función
Verifica que funcione correctamente.

## Caso de Estudio: Tienda en Línea Simple

### Problema:
Crear un programa que:
1. Pide productos y precios
2. Calcula el total
3. Aplica descuento si es cliente VIP
4. Calcula impuesto
5. Muestra el recibo

### Solución Modular:

```python
def obtener_carrito():
    """Obtiene los productos del carrito"""
    carrito = []
    while True:
        producto = input("Producto (o 'fin' para terminar): ")
        if producto.lower() == "fin":
            break
        precio = float(input("Precio: "))
        carrito.append((producto, precio))
    return carrito

def calcular_subtotal(carrito):
    """Suma todos los precios"""
    total = 0
    for producto, precio in carrito:
        total = total + precio
    return total

def aplicar_descuento(subtotal, es_vip):
    """Aplica descuento si es VIP"""
    if es_vip:
        return subtotal * 0.9  # 10% de descuento
    return subtotal

def calcular_impuesto(monto):
    """Calcula el impuesto (21%)"""
    return monto * 0.21

def calcular_total(subtotal, impuesto):
    """Calcula el total final"""
    return subtotal + impuesto

def mostrar_recibo(carrito, subtotal, descuento, impuesto, total):
    """Muestra el recibo formateado"""
    print("\n" + "="*40)
    print("RECIBO")
    print("="*40)
    for producto, precio in carrito:
        print(f"{producto:20} ${precio:>8.2f}")
    print("-"*40)
    print(f"Subtotal:           ${subtotal:>8.2f}")
    if descuento > 0:
        print(f"Descuento VIP:      ${descuento:>8.2f}")
    print(f"Impuesto (21%):     ${impuesto:>8.2f}")
    print("-"*40)
    print(f"TOTAL:              ${total:>8.2f}")
    print("="*40)

# Programa principal
carrito = obtener_carrito()
es_vip = input("¿Eres cliente VIP? (s/n): ").lower() == "s"

subtotal = calcular_subtotal(carrito)
subtotal_con_descuento = aplicar_descuento(subtotal, es_vip)
descuento_aplicado = subtotal - subtotal_con_descuento
impuesto = calcular_impuesto(subtotal_con_descuento)
total = calcular_total(subtotal_con_descuento, impuesto)

mostrar_recibo(carrito, subtotal, descuento_aplicado, impuesto, total)
```

## Ventajas de Este Enfoque

1. **Fácil de entender**: Cada función es clara
2. **Fácil de probar**: Prueba cada función por separado
3. **Fácil de modificar**: Cambia una función sin afectar otras
4. **Reutilizable**: Usa las funciones en otros programas

## Proyecto Único - Introducción

El "Proyecto Único" de este curso es una aplicación que usará TODO lo aprendido hasta aquí:
- Funciones bien organizadas
- Entrada/salida clara
- Lógica modular

Ejemplos posibles:
- Sistema de biblioteca
- Gestor de tareas
- Calculadora avanzada
- Sistema de inventario

---

**Próxima clase**: Veremos ejemplos prácticos de problemas pequeños resueltos con funciones.

