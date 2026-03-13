# Semana 13 - Clase A: Diseño Bottom-Up

## Hook
**"Bottom-Up es como fabricar elementos prefabricados: primero haces la viga, la columna, y luego armas el edificio."**

---

## Top-Down vs Bottom-Up

**TOP-DOWN:** Problema grande → partes pequeñas
- Empiezas sabiendo qué necesitas
- Divides en partes más pequeñas

**BOTTOM-UP:** Partes pequeñas → problema grande
- Empiezas sabiendo las fórmulas básicas
- Las combinas en funciones mayores

---

## Estrategia Bottom-Up

```
NIVEL 1: Funciones atómicas (pequeñas)
area_circulo(r)
area_rectangulo(b, h)
volumen_cilindro(r, h)

NIVEL 2: Combina nivel 1
costo_elemento(volumen, precio)
peso_elemento(volumen, densidad)

NIVEL 3: Combina nivel 2
presupuesto_losa()
presupuesto_columna()

NIVEL 4: Combina nivel 3
presupuesto_casa()
```

---

## Ventaja

Tienes una "caja de herramientas" reutilizable en CUALQUIER proyecto.

---

## Aplicación Civil

```python
# HERRAMIENTAS (NIVEL 1-2)
- Biblioteca de fórmulas geométricas
- Conversores de unidades
- Cálculos de propiedades de materiales

# PROYECTOS (NIVEL 3-4)
- Casa específica
- Edificio específico
- Puente específico
- ... cualquier proyecto
```

---

## Próxima Clase

Comparación: hacer MISMO problema con Top-Down y Bottom-Up.
