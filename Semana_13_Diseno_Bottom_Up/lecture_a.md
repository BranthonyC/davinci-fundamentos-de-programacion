# Clase A: Diseño Bottom-Up - Semana 13

## ¿Qué es Bottom-Up?

**Bottom-Up** significa "de abajo hacia arriba". Empiezas con componentes pequeños y reutilizables, luego los combinas en soluciones más grandes.

### Analogía: Construir con LEGO

Con LEGO:
- Comienzas con piezas básicas
- Las combinas en estructuras más grandes
- Las estructuras se reutilizan

En programación:
- Comienza con funciones pequeñas y reutilizables
- Las combinas en módulos
- Los módulos se reutilizan en diferentes programas

## Proceso Bottom-Up

### Paso 1: Identificar Componentes Básicos
¿Cuáles son las operaciones primitivas?

Ejemplo: "Sistema de gestión de tareas"
- Crear tarea
- Marcar completada
- Eliminar tarea
- Listar tareas

### Paso 2: Crear Funciones Reutilizables
Escribe funciones genéricas que puedas usar en muchos contextos.

```python
# Funciones básicas reutilizables
def agregar_a_lista(lista, elemento):
    lista.append(elemento)
    return lista

def eliminar_de_lista(lista, indice):
    if 0 <= indice < len(lista):
        return lista[:indice] + lista[indice+1:]
    return lista

def buscar_en_lista(lista, criterio):
    for i, elemento in enumerate(lista):
        if criterio(elemento):
            return i
    return -1
```

### Paso 3: Construir Soluciones Mayores
Usa las funciones básicas para crear soluciones específicas.

```python
def sistema_tareas():
    """Construida sobre funciones básicas"""
    tareas = []
    
    while True:
        opcion = menu()
        
        if opcion == "1":
            tarea = input("Tarea: ")
            agregar_a_lista(tareas, {"texto": tarea, "hecha": False})
        elif opcion == "2":
            mostrar_tareas(tareas)
```

## Ejemplo: Biblioteca de Utilidades

### Utilidades Básicas

```python
# Funciones de lista
def suma_lista(numeros):
    return sum(numeros)

def promedio_lista(numeros):
    if not numeros:
        return 0
    return suma_lista(numeros) / len(numeros)

def maximo_lista(numeros):
    return max(numeros)

def minimo_lista(numeros):
    return min(numeros)

# Funciones de validación
def es_numero_valido(valor, minimo, maximo):
    try:
        num = float(valor)
        return minimo <= num <= maximo
    except ValueError:
        return False

def es_email_valido(email):
    return "@" in email and "." in email
```

### Usando las Utilidades

```python
def sistema_calificaciones():
    """Usa funciones de utilidad"""
    calificaciones = []
    
    while True:
        cal_str = input("Calificación (0-100): ")
        
        if es_numero_valido(cal_str, 0, 100):
            cal = float(cal_str)
            calificaciones.append(cal)
        else:
            print("Inválido")
        
        if input("¿Otra? (s/n): ").lower() == "n":
            break
    
    print(f"Promedio: {promedio_lista(calificaciones)}")
    print(f"Máximo: {maximo_lista(calificaciones)}")
    print(f"Mínimo: {minimo_lista(calificaciones)}")
```

## Ventajas del Enfoque Bottom-Up

1. **Reutilización**: Las funciones se usan en múltiples contextos
2. **Modularidad**: Componentes independientes
3. **Testeable**: Fácil probar funciones pequeñas
4. **Flexible**: Combina de diferentes formas
5. **Económico**: Menos código duplicado

## Top-Down vs Bottom-Up

| Top-Down | Bottom-Up |
|----------|-----------|
| Grande → Pequeño | Pequeño → Grande |
| Estructura clara | Flexibilidad |
| Planeación detallada | Experimentación |
| Mejor para proyectos grandes | Mejor para componentes |

## Enfoque Híbrido

En proyectos reales, usamos ambos:
- **Top-Down** para la arquitectura general
- **Bottom-Up** para crear librerías reutilizables

---

**Próxima clase**: Comparación completa y decisión de cuándo usar cada uno.

