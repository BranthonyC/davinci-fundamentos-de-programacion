# Diapositivas: Scope, Parámetros Avanzados y Composición - Semana 10

## Diapositiva 1: Scope - Local vs Global
```python
# Variable GLOBAL
contador = 0

def incrementar():
    global contador     # Usar global
    contador += 1

# Variable LOCAL
def crear_nombre():
    nombre = "Juan"    # Solo existe aquí
    return nombre
```

---

## Diapositiva 2: Regla de Alcance
```
Variable → Busca en:
1. Función actual (local)
2. Función exterior (si está dentro)
3. Programa completo (global)
4. Funciones built-in (si existe)
```

---

## Diapositiva 3: Parámetros por Defecto
```python
def saludar(nombre, saludo="Hola"):
    return f"{saludo}, {nombre}"

# Con valor por defecto
print(saludar("Juan"))
# Resultado: Hola, Juan

# Sobreescribir
print(saludar("Juan", "Buenos días"))
# Resultado: Buenos días, Juan
```

---

## Diapositiva 4: Argumentos Nombrados
```python
def presentar(nombre, edad, ciudad):
    return f"{nombre} tiene {edad} años"

# Posicional
presentar("Juan", 25, "Madrid")

# Nombrado
presentar(edad=25, nombre="Juan", ciudad="Madrid")

# Mezclar
presentar("Juan", ciudad="Madrid", edad=25)
```

---

## Diapositiva 5: *args - Múltiples Argumentos
```python
def sumar_todos(*numeros):
    total = 0
    for num in numeros:
        total += num
    return total

print(sumar_todos(1, 2, 3))        # 6
print(sumar_todos(1, 2, 3, 4, 5))  # 15
```

---

## Diapositiva 6: **kwargs - Parámetros Clave
```python
def crear_perfil(**datos):
    for clave, valor in datos.items():
        print(f"{clave}: {valor}")

crear_perfil(nombre="Juan", edad=25, ciudad="Madrid")
```

---

## Diapositiva 7: Composición - Funciones Anidadas
```python
def funcion_externa():
    x = 10
    
    def funcion_interna():
        print(x)  # Accede a x
    
    funcion_interna()

funcion_externa()  # 10
```

---

## Diapositiva 8: Funciones Llamando Funciones
```python
def obtener_edad():
    return int(input("Edad: "))

def categorizar_edad(edad):
    if edad < 18:
        return "menor"
    return "adulto"

def mostrar_categoria():
    edad = obtener_edad()
    cat = categorizar_edad(edad)
    print(f"Eres {cat}")

mostrar_categoria()
```

---

## Diapositiva 9: Ejemplo - Sistema de Calificaciones
```
obtener_calificaciones() → devuelve 3 notas
        ↓
calcular_promedio() → devuelve promedio
        ↓
determinar_letra() → devuelve A/B/C/D/F
        ↓
mostrar_resultado() → imprime todo
```

---

## Diapositiva 10: Buenas Prácticas
```
✓ Nombres descriptivos
✓ Una función = Una responsabilidad
✓ Documentación (docstrings)
✓ Parámetros claros
✓ Valores por defecto
✗ Evita variables globales
```

