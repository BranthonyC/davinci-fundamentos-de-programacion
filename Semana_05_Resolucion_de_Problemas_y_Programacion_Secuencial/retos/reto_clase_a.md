# Reto Clase A - Semana 5 - Método de Polya en Acción

## Tiempo estimado: 30 minutos
## Herramienta recomendada: Excalidraw (dibujar), Thonny (codificar)

## Descripción

George Polya enseñó un método para resolver problemas en 4 pasos:
1. ENTENDER el problema
2. CREAR un plan
3. EJECUTAR el plan
4. VERIFICAR la solución

Aplicaremos esto a un problema real: "Una tienda vende productos a $10 cada uno. 
Aplica 12% IVA. Los miembros pagan 10% de descuento. Calcula el precio final."

## Solución Esperada

```python
# Paso 1: ENTENDER
# Variables: precio_base, iva, descuento, cantidad

# Paso 2: CREAR PLAN
# precio_con_iva = precio_base * 1.12
# precio_final = precio_con_iva * 0.9 (si es miembro)

# Paso 3: EJECUTAR
precio_base = 10
iva = 0.12
descuento = 0.10

cantidad = int(input("¿Cuántos productos? "))
es_miembro = input("¿Es miembro? (si/no): ").lower() == "si"

precio_con_iva = precio_base * (1 + iva)
print(f"Precio con IVA: ${precio_con_iva:.2f}")

if es_miembro:
    precio_final = precio_con_iva * (1 - descuento)
else:
    precio_final = precio_con_iva

total = precio_final * cantidad
print(f"Total: ${total:.2f}")

# Paso 4: VERIFICAR
# ¿Si cantidad=1, es_miembro=False: 10*1.12 = 11.2? Sí
# ¿Si cantidad=1, es_miembro=True: 10*1.12*0.9 = 10.08? Sí
```

