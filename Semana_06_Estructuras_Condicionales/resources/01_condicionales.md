# Estructuras Condicionales

## Definición

Las estructuras condicionales permiten que un programa ejecute diferentes bloques de código dependiendo de si una condición es verdadera o falsa.

## Tipo de Dato Booleano

### Valores Posibles
- **True** (Verdadero)
- **False** (Falso)

### Ejemplos
```python
lluvia = True
es_adulto = False
resultado = 5 > 3  # True
```

## Operadores de Comparación

| Operador | Significado | Ejemplo |
|---|---|---|
| `==` | Igual a | `x == 5` |
| `!=` | Distinto a | `x != 0` |
| `<` | Menor que | `edad < 18` |
| `>` | Mayor que | `edad > 65` |
| `<=` | Menor o igual | `precio <= 100` |
| `>=` | Mayor o igual | `nota >= 70` |

## Operadores Lógicos

### AND (Y)
- Devuelve True si **ambas** condiciones son verdaderas
- Si una es falsa → resultado es False

```python
if edad >= 18 and tiene_licencia:
    print("Puede conducir")

# edad=25, tiene_licencia=True → Puede conducir
# edad=15, tiene_licencia=True → No puede conducir
```

### OR (O)
- Devuelve True si **al menos una** condición es verdadera
- Solo es False si ambas son falsas

```python
if es_fin_semana or es_festivo:
    print("No hay trabajo")

# es_fin_semana=True, es_festivo=False → No hay trabajo
```

### NOT (No)
- Invierte el resultado de una condición
- True se convierte en False y viceversa

```python
if not lluvia:
    print("Buen tiempo para pasear")

# lluvia=False → Buen tiempo para pasear
```

## Sentencia IF

### Sintaxis Básica
```python
if condicion:
    bloque_verdadero
```

### Características
- Se ejecuta solo si condición es True
- Indentación es obligatoria
- Los dos puntos (`:`) son obligatorios

### Ejemplo
```python
temperatura = 25
if temperatura > 20:
    print("Hace calor")
```

## Sentencia IF-ELSE

### Sintaxis
```python
if condicion:
    bloque_si_verdadero
else:
    bloque_si_falso
```

### Ejemplo
```python
calificacion = 65
if calificacion >= 70:
    print("Aprobaste")
else:
    print("Necesitas recuperar")
```

## Sentencia IF-ELIF-ELSE

### Sintaxis
```python
if condicion1:
    bloque1
elif condicion2:
    bloque2
elif condicion3:
    bloque3
else:
    bloque_por_defecto
```

### Características
- Múltiples condiciones alternativas
- Se evalúa de arriba a abajo
- Solo se ejecuta el primer bloque verdadero
- Las siguientes condiciones no se evalúan

### Ejemplo
```python
hora = 14
if hora < 12:
    saludo = "Buenos días"
elif hora < 18:
    saludo = "Buenas tardes"
else:
    saludo = "Buenas noches"
print(saludo)  # Imprime: Buenas tardes
```

## Anidamiento de Condicionales

Puedes poner if dentro de if:

```python
edad = 25
tiene_permiso = True

if edad >= 18:
    if tiene_permiso:
        print("Puede conducir")
    else:
        print("Es mayor pero no tiene permiso")
else:
    print("Es menor de edad")
```

## Errores Comunes

### Error 1: Olvidar los dos puntos
```python
if x > 5      # ❌ Falta ':'
    print(x)
```

### Error 2: Usar = en lugar de ==
```python
if x = 5:     # ❌ Asigna, no compara
    print(x)

# Correcto:
if x == 5:    # ✓ Compara correctamente
    print(x)
```

### Error 3: Indentación incorrecta
```python
if x > 5:
print(x)      # ❌ No está indentado

# Correcto:
if x > 5:
    print(x)  # ✓ Está indentado
```

### Error 4: Comparar tipos diferentes
```python
if "10" == 10:     # False (string ≠ número)
if "10" == "10":   # True
if 10 == 10:       # True
```

## Mejores Prácticas

1. **Claridad**: Las condiciones deben ser fáciles de entender
2. **Legibilidad**: Usa nombres significativos
3. **Simplicidad**: Evita condiciones muy complejas
4. **Documentación**: Comenta lógica no obvia
5. **Pruebas**: Verifica todos los caminos posibles

## Resumen

Las condicionales son fundamentales para:
- Tomar decisiones en el programa
- Responder a diferentes datos de entrada
- Controlar el flujo de ejecución
- Crear programas más inteligentes y flexibles
