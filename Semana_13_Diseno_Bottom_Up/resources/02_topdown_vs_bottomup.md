# Top-Down vs Bottom-Up

## Comparativa Rápida

| Aspecto | Top-Down | Bottom-Up |
|---|---|---|
| Inicio | Problema completo | Operaciones básicas |
| Flujo | Descompone hacia abajo | Construye hacia arriba |
| Visión | Global primero | Detalle primero |
| Cuando usar | Problema nuevo | Problema conocido |
| Riesgo | Olvidar detalles | Funciones innecesarias |

## Top-Down

### Qué es
Comienza con el problema general y lo divide en subproblemas.

### Proceso
```
Problema General
├── Subproblema 1
│   ├── Subproblema 1.1
│   └── Subproblema 1.2
├── Subproblema 2
└── Subproblema 3
```

### Ejemplo: Sistema de Notas
```
Calcular nota final
├── Obtener calificaciones
├── Calcular promedio ponderado
└── Asignar letra
```

### Ventajas
- ✓ Vista clara del problema
- ✓ Menos código innecesario
- ✓ Directo al objetivo

### Desventajas
- ✗ Puede ser desorganizado sin disciplina
- ✗ Menos reutilización

## Bottom-Up

### Qué es
Comienzas con funciones pequeñas y simples, luego las combinas.

### Proceso
```
Función básica A
Función básica B
Función básica C
    ↓
Función nivel 2 (usa A, B, C)
    ↓
Función nivel 3 (usa nivel 2)
    ↓
Solución completa
```

### Ejemplo: Sistema de Notas
```
def obtener_valor(prompt):
    # Básica: obtener entrada

def calcular_ponderado(notas, pesos):
    # Básica: multiplicar y sumar

def asignar_letra(promedio):
    # Básica: comparar y retornar

def procesar_estudiante():
    # Nivel 2: combina las tres básicas
```

### Ventajas
- ✓ Código muy reutilizable
- ✓ Fácil testing
- ✓ Modular

### Desventajas
- ✗ Puede crear funciones innecesarias
- ✗ Requiere visión clara del dominio

## Ejemplo Práctico: Calculadora de Descuento

### Enfoque Top-Down

```python
def calcular_precio_final(precio, codigo_descuento):
    """Función principal"""
    
    # Paso 1: Determinar porcentaje
    porcentaje = determinar_descuento(codigo_descuento)
    
    # Paso 2: Calcular descuento
    monto_descuento = calcular_monto_descuento(precio, porcentaje)
    
    # Paso 3: Calcular final
    final = restar_descuento(precio, monto_descuento)
    
    return final

def determinar_descuento(codigo):
    if codigo == "PROMO10":
        return 0.10
    elif codigo == "PROMO20":
        return 0.20
    else:
        return 0

def calcular_monto_descuento(precio, porcentaje):
    return precio * porcentaje

def restar_descuento(precio, descuento):
    return precio - descuento
```

### Enfoque Bottom-Up

```python
# Funciones primitivas
def multiplicar(a, b):
    return a * b

def restar(a, b):
    return a - b

def mapear_codigo(codigo):
    codigos = {"PROMO10": 0.10, "PROMO20": 0.20}
    return codigos.get(codigo, 0)

# Funciones de nivel medio
def aplicar_porcentaje(precio, porcentaje):
    descuento = multiplicar(precio, porcentaje)
    return restar(precio, descuento)

# Función de nivel superior
def obtener_precio_final(precio, codigo):
    porcentaje = mapear_codigo(codigo)
    return aplicar_porcentaje(precio, porcentaje)
```

## Cuándo Elegir Cada Una

### Usa Top-Down cuando:
1. Es un problema nuevo
2. No conoces bien el dominio
3. Necesitas visión clara inicial
4. Proyecto exploratorio
5. Requiere diseño arquitectónico

### Usa Bottom-Up cuando:
1. Reuses código existente
2. Dominio bien conocido
3. Necesitas máxima reutilización
4. Sistema modular
5. Code library

## Enfoque Híbrido Recomendado

### Fase 1: Análisis (Top-Down)
- Descompone el problema
- Identifica módulos principales

### Fase 2: Implementación (Bottom-Up)
- Crea funciones básicas
- Prueba cada una
- Combina progresivamente

### Fase 3: Integración
- Conecta todos los módulos
- Prueba sistema completo
- Optimiza si es necesario

## Conclusión

Ambas tienen méritos. La clave es:
- **Empezar con Top-Down** (visión clara)
- **Implementar con Bottom-Up** (código modular)
- **Pensar en reutilización** desde el inicio
