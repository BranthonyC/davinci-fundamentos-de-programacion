# Retos Clase A - Semana 11: Calculadora de Muros de Block

## Tarea: Implementar Calculadora de Muros

**Especificaciones:**
- Largo: 20m
- Alto: 3m
- Block: 20cm × 15cm
- Precio block: Q8/unidad
- Mortero: 1 saco per 5m²
- Precio mortero: Q50/saco

**Funciones a implementar:**

1. `area_muro(largo, alto)` → área m²

2. `bloques_necesarios(area, ancho_block=0.20, alto_block=0.15, desperdicio=0.05)` → cantidad

3. `mortero_necesario(area)` → sacos

4. `costo_muro(largo, alto, precio_block=8, precio_mortero=50)` → diccionario con desglose

**Output esperado:**
```
Presupuesto Muro
Bloques: XXX × Q8 = Q XXX
Mortero: XX sacos × Q50 = Q XXX
TOTAL: Q XXXX
```

**Bonus:** Agregar función para múltiples muros.
