# Pruebas y Debugging

## Tipos de Pruebas

### 1. Pruebas Unitarias
Probar función individual:
```python
def sumar(a, b):
    return a + b

# Prueba
assert sumar(2, 3) == 5
assert sumar(-1, 1) == 0
assert sumar(0, 0) == 0
```

### 2. Pruebas de Integración
Probar múltiples funciones juntas:
```python
# Agregar estudiante
agregar_estudiante(lista, "Juan", 20)

# Buscar
est = buscar_por_id(lista, 1)

# Verificar que está
assert est is not None
assert est['nombre'] == "Juan"
```

### 3. Pruebas de Aceptación
¿Funciona como esperaba el usuario?
```
Caso de uso: "Agregar un estudiante"
1. Usuario selecciona opción 1
2. Ingresa datos válidos
3. Sistema agrega y confirma
4. Usuario puede verlo en lista
```

## Estrategia de Testing

### Niveles de Cobertura
```
100%: Todas las líneas
80%: Mayor que 80%
50%: Mejor que nada
0%: ¿Por qué hiciste esto?
```

### Casos de Prueba

#### Caso Normal
```python
# Entrada válida, resultado esperado
edad = 20
resultado = obtener_categoria_edad(edad)
assert resultado == "Adulto"
```

#### Caso Límite
```python
# Valores en los extremos
edad = 0  # Mínimo
edad = 150  # Máximo
edad = 18  # En frontera
```

#### Caso Negativo
```python
# Entrada inválida
edad = -5
# Debe rechazar o manejar error
```

## Debugging Técnicas

### 1. Print Debugging
```python
def buscar(lista, id):
    print(f"DEBUG: Buscando ID {id}")
    for est in lista:
        print(f"DEBUG: Comparando {est['id']} == {id}")
        if est['id'] == id:
            print(f"DEBUG: ¡Encontrado!")
            return est
    print(f"DEBUG: No encontrado")
    return None
```

### 2. Breakpoints Mentales
Rastrear ejecución mentalmente:
```
1. Se ingresa lista = [A, B, C]
2. Se ingresa id = 2
3. Loop itera: A.id != 2
4. Loop itera: B.id == 2 → encontrado
5. Retorna B
```

### 3. Simplificar Reproducción
```python
# En lugar de:
# 1. Ejecutar programa
# 2. Navegar menú
# 3. Llenar formulario
# 4. Ver si falla

# Hacer:
lista = [{'id': 1, 'nombre': 'Test'}]
resultado = buscar_por_id(lista, 1)
print(resultado)
```

## Errores Comunes y Cómo Evitarlos

### 1. IndexError: Índice Fuera de Rango
```python
# ❌ Error
lista = [1, 2, 3]
valor = lista[5]  # IndexError

# ✓ Verificar primero
if len(lista) > 5:
    valor = lista[5]
```

### 2. KeyError: Clave no existe
```python
# ❌ Error
est = {'nombre': 'Juan'}
edad = est['edad']  # KeyError

# ✓ Usar .get()
edad = est.get('edad', 'No registrado')
```

### 3. Modificar lista mientras iteras
```python
# ❌ Error
for est in estudiantes:
    if est['id'] == 5:
        estudiantes.remove(est)  # ¡Problema!

# ✓ Crear nueva lista
nueva_lista = [e for e in estudiantes if e['id'] != 5]
```

### 4. Variable no inicializada
```python
# ❌ Error
for valor in lista:
    suma = suma + valor  # suma no existe

# ✓ Inicializar primero
suma = 0
for valor in lista:
    suma = suma + valor
```

## Debugging Step-by-Step

1. **Reproducir el error**
   - ¿En qué situación ocurre?
   - ¿Se puede reproducir siempre?

2. **Aislar el problema**
   - ¿Qué línea causa el error?
   - Usa print para ver variables

3. **Verificar suposiciones**
   - ¿Es realmente lo que creo?
   - Print para confirmar valores

4. **Formular hipótesis**
   - ¿Por qué pasó esto?
   - ¿Qué cambio lo arreglaría?

5. **Probar solución**
   - Hacer cambio
   - Verificar que funciona

## Herramientas y Tips

### Print Debugging Efectivo
```python
# Malo
print(x)  # ¿Qué es x?

# Bueno
print(f"Variable x = {x}, tipo = {type(x)}")

# Mejor aún
print(f"DEBUG [linea 45]: x = {x}")
```

### Usar Assertions para Verificar
```python
def procesar(valor):
    assert valor is not None, "Valor no puede ser None"
    assert isinstance(valor, int), "Debe ser entero"
    # Continuar con confianza
```

## Conclusión

Las pruebas y debugging son habilidades esenciales. Invierte tiempo aquí y ahorrarás luego.
