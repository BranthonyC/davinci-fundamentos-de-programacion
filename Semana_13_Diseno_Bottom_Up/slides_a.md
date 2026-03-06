# Diapositivas: Diseño Bottom-Up - Semana 13

## Diapositiva 1: Pequeño → Grande
```
Bottom-Up
Pequeñas funciones
    ↓
Módulos
    ↓
Programa
```

---

## Diapositiva 2: Analogía LEGO
```
LEGO:
Piezas básicas
    ↓
Estructuras
    ↓
Castillo completo

Programación:
Funciones básicas
    ↓
Módulos
    ↓
Sistema completo
```

---

## Diapositiva 3: Proceso
```
1. Identificar componentes básicos
2. Crear funciones reutilizables
3. Construir soluciones mayores
4. Combinar de diferentes formas
```

---

## Diapositiva 4: Biblioteca de Utilidades
```python
# Funciones reutilizables

def suma_lista(numeros):
    return sum(numeros)

def promedio_lista(numeros):
    return suma_lista(numeros) / len(numeros)

# Se reutilizan en diferentes programas
```

---

## Diapositiva 5: Ejemplo Práctico
```
Funciones básicas:
- agregar_a_lista()
- eliminar_de_lista()
- buscar_en_lista()

Sistemas:
- Sistema de tareas
- Sistema de inventario
- Sistema de contactos
```

---

## Diapositiva 6: Reutilización
```
Función escrita → Se usa en:
- Programa A
- Programa B
- Programa C

Ahorro: 3x menos código
```

---

## Diapositiva 7: Ventajas
```
✓ Reutilización máxima
✓ Código modular
✓ Fácil de probar
✓ Flexible
✓ Menos duplicación
```

---

## Diapositiva 8: Desventajas
```
✗ Requiere refactor
✗ Estructura no clara inicialmente
✗ Difícil coordinar equipo
```

---

## Diapositiva 9: Top-Down vs Bottom-Up
```
Top-Down: Grande → Pequeño
  Mejor para: Proyectos grandes definidos

Bottom-Up: Pequeño → Grande
  Mejor para: Componentes reutilizables
```

---

## Diapositiva 10: Enfoque Híbrido (Mejor)
```
Estructura general (Top-Down)
    ↓
Usa funciones reutilizables (Bottom-Up)
    ↓
Programa completo y flexible
```

