# Programación Secuencial

## Definición

La programación secuencial es el modelo más simple de programación donde:
- Las instrucciones se ejecutan **una después de otra**
- El orden es **lineal**: de inicio a fin
- **No hay bifurcaciones** (aún)
- Cada instrucción se ejecuta **una sola vez**

## Estructura Básica

```
ENTRADA
   ↓
PROCESAMIENTO
   ↓
SALIDA
```

## Patrones Comunes

### Patrón 1: Lectura - Cálculo - Impresión
```python
# 1. Entrada
numero = int(input("Ingresa un número: "))

# 2. Procesamiento
resultado = numero * 2

# 3. Salida
print(f"El resultado es: {resultado}")
```

### Patrón 2: Múltiples Operaciones
```python
# Entrada
x = float(input("Valor x: "))
y = float(input("Valor y: "))

# Procesamiento paso a paso
suma = x + y
resta = x - y
producto = x * y

# Salida
print(f"Suma: {suma}")
print(f"Resta: {resta}")
print(f"Producto: {producto}")
```

### Patrón 3: Cálculos Dependientes
```python
# Entrada
base = float(input("Base del triángulo: "))
altura = float(input("Altura del triángulo: "))

# Procesamiento
area = (base * altura) / 2
print(f"Área: {area}")
```

## Características

| Característica | Descripción |
|---|---|
| **Orden** | Las instrucciones se ejecutan en el orden escritas |
| **Linealidad** | El flujo va siempre hacia adelante |
| **Simplicidad** | Fácil de seguir y entender |
| **Determinismo** | Mismo input siempre da mismo output |
| **Depuración** | Fácil de identificar errores |

## Ventajas

- ✓ Fácil de entender y escribir
- ✓ Directo y sin complejidad
- ✓ Ideal para programas simples
- ✓ Bajo potencial de errores lógicos

## Limitaciones

- ✗ No maneja decisiones
- ✗ No puede repetir código
- ✗ Poco flexible
- ✗ No apto para problemas complejos

## Casos de Uso

1. **Cálculos matemáticos simples**
   - Convertir unidades
   - Calcular áreas
   - Resolver ecuaciones lineales

2. **Procesamiento de datos básico**
   - Leer valores
   - Transformar datos
   - Mostrar resultados

3. **Algoritmos simples**
   - Ordenar dos números
   - Encontrar máximo de dos valores
   - Calcular promedios

## Próximos Pasos

Tras dominar programación secuencial, aprenderemos:
- **Condicionales**: Para tomar decisiones (if/else)
- **Ciclos**: Para repetir acciones (while/for)
- **Funciones**: Para organizar y reutilizar código

## Conclusión

La programación secuencial es el fundamento. Dominarla es esencial antes de avanzar.
