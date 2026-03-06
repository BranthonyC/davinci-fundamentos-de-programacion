# Diseño Bottom-Up

## Definición

**Bottom-Up** (De Abajo Hacia Arriba) es una estrategia de diseño donde:
- Comienzas identificando funciones simples y básicas
- Construyes funciones más complejas usando las simples
- Avanzas hacia problemas más grandes

## Analogía

Imagina construir una casa:
- **Bottom-Up**: Primero haces cimientos, luego paredes, luego techo
- **Top-Down**: Primero visualizas la casa completa, luego divides tareas

## Pasos del Diseño Bottom-Up

### 1. Identificar Operaciones Básicas
```
Análisis → ¿Qué operaciones primitivas necesito?
```

### 2. Implementar Funciones Primitivas
```
Código → Crear funciones para operaciones básicas
```

### 3. Combinar en Funciones de Nivel Medio
```
Composición → Usar básicas para crear intermedias
```

### 4. Integrar en Solución Final
```
Integración → Combinar todo para resolver problema
```

## Ventajas

- ✓ Reutilización de código
- ✓ Funciones pequeñas y testables
- ✓ Modular y flexible
- ✓ Menos probabilidad de errores
- ✓ Fácil mantenimiento

## Desventajas

- ✗ Requiere prever qué funciones necesitarás
- ✗ Puede generar funciones innecesarias
- ✗ Visión menos clara del problema global (al inicio)

## Ejemplo: Sistema de Cálculo de Sueldo

### Funciones Básicas (Nivel 1)
```python
def calcular_igss(salario):
    return salario * 0.0367

def calcular_isr(salario):
    return salario * 0.10  # Simplificado

def restar(a, b):
    return a - b
```

### Funciones Intermedias (Nivel 2)
```python
def calcular_descuentos(salario):
    igss = calcular_igss(salario)
    isr = calcular_isr(salario)
    return restar(igss, isr)

def calcular_neto(salario):
    descuentos = calcular_descuentos(salario)
    return restar(salario, descuentos)
```

### Función Final (Nivel 3)
```python
def procesar_nomina(salario):
    neto = calcular_neto(salario)
    return neto
```

## Cuándo Usar Bottom-Up

- ✓ Problemas bien definidos
- ✓ Requerimientos claros
- ✓ Código reutilizable
- ✗ Problemas poco claros (mejor Top-Down primero)
- ✗ Proyecto experimental

## Mejor Práctica: Híbrido

En la práctica, combina ambas:
1. **Top-Down** inicial: Visualizar problema
2. **Bottom-Up** implementación: Construir funciones
3. **Integración**: Combinar todo

## Conclusión

Bottom-Up fomenta código modular y reutilizable. Es especialmente útil cuando ya conoces bien el dominio del problema.
