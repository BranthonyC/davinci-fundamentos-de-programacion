# Match-Case en Python

## Introducción

**match-case** es una característica moderna de Python (3.10+) que permite seleccionar entre múltiples opciones de forma más elegante que if-elif-else.

## Diferencia entre IF-ELIF-ELSE y MATCH-CASE

### IF-ELIF-ELSE
```python
dia = 3
if dia == 1:
    nombre = "Lunes"
elif dia == 2:
    nombre = "Martes"
elif dia == 3:
    nombre = "Miércoles"
else:
    nombre = "Día inválido"
```

### MATCH-CASE
```python
dia = 3
match dia:
    case 1:
        nombre = "Lunes"
    case 2:
        nombre = "Martes"
    case 3:
        nombre = "Miércoles"
    case _:
        nombre = "Día inválido"
```

## Sintaxis Básica

```python
match expresion:
    case valor1:
        bloque1
    case valor2:
        bloque2
    case valor3 | valor4:  # Múltiples valores
        bloque3
    case _:  # Caso por defecto
        bloque_por_defecto
```

## Características Principales

### 1. Estructura Limpia
- Más legible que múltiples elif
- Intención clara: seleccionar una opción

### 2. Caso por Defecto
- `case _:` es el comodín (equivalente a else)
- Se ejecuta si ningún otro caso coincide

### 3. Múltiples Valores en un Caso
```python
operacion = "+"
match operacion:
    case "+" | "plus":
        resultado = a + b
    case "-" | "minus":
        resultado = a - b
```

### 4. Guardias (Condiciones Adicionales)
```python
edad = 20
match edad:
    case 0:
        etapa = "Bebé"
    case 1 | 2 | 3:
        etapa = "Niño pequeño"
    case x if x < 13:
        etapa = "Niño"
    case x if 13 <= x < 18:
        etapa = "Adolescente"
    case _:
        etapa = "Adulto"
```

## Ejemplos Prácticos

### Ejemplo 1: Seleccionar Operación
```python
operador = "/"
a = 10
b = 2

match operador:
    case "+":
        resultado = a + b
    case "-":
        resultado = a - b
    case "*":
        resultado = a * b
    case "/":
        resultado = a / b if b != 0 else "Error"
    case _:
        resultado = "Operador desconocido"

print(f"Resultado: {resultado}")
```

### Ejemplo 2: Clasificar Calificación
```python
calificacion = 85
match calificacion:
    case _ if calificacion >= 90:
        letra = "A"
    case _ if calificacion >= 80:
        letra = "B"
    case _ if calificacion >= 70:
        letra = "C"
    case _ if calificacion >= 60:
        letra = "D"
    case _:
        letra = "F"
```

## Ventajas

1. **Más legible** que múltiples elif
2. **Código más conciso**
3. **Intención clara**
4. **Manejo de múltiples valores** simplificado
5. **Guardias** para condiciones complejas

## Limitaciones

1. Requiere Python 3.10 o superior
2. No es mejor en todos los casos (if sigue siendo válido)
3. Si tienes condiciones complejas, if sigue siendo más flexible

## Cuándo Usar Cada Uno

### Usa MATCH-CASE cuando:
- Comparas una variable contra múltiples valores constantes
- Tienes muchas opciones discretas
- Quieres código más legible

### Usa IF-ELIF-ELSE cuando:
- Tienes condiciones complejas
- Trabajas con Python < 3.10
- Las condiciones no son valores simples

## Conclusión

**match-case** es una herramienta moderna y elegante para decisiones basadas en valores. Sin embargo, if-elif-else sigue siendo válido y ampliamente usado.
