# Recurso: Diseño Modular

## Concepto

Modularidad significa dividir un sistema en módulos independientes.

Cada módulo:
- Tiene una responsabilidad clara
- Puede probarse independientemente
- Es reutilizable
- Tiene una interfaz clara

## Principios

### 1. Responsabilidad Única
```python
# Malo - hace dos cosas
def obtener_y_procesar():
    edad = int(input("Edad: "))
    if edad >= 18:
        print("Adulto")
    else:
        print("Menor")

# Bueno - responsabilidades separadas
def obtener_edad():
    return int(input("Edad: "))

def clasificar_edad(edad):
    return "Adulto" if edad >= 18 else "Menor"

edad = obtener_edad()
print(clasificar_edad(edad))
```

### 2. Baja Acoplación
Las funciones deben ser independientes.

```python
# Malo - acoplación alta
def procesar_pedido(cliente_id):
    # Accede a base de datos global
    cliente = clientes_globales[cliente_id]
    procesador.procesar(cliente)

# Bueno - acoplación baja
def procesar_pedido(cliente):
    # Recibe cliente como parámetro
    return aplicar_descuentos(cliente)
```

### 3. Alta Cohesión
Las funciones relacionadas deben agruparse.

## Patrón: Entrada → Procesamiento → Salida

```python
def resuelve_problema(entrada):
    # Paso 1: Procesar entrada
    datos_procesados = procesar(entrada)
    
    # Paso 2: Aplicar lógica
    resultado = aplicar_logica(datos_procesados)
    
    # Paso 3: Formatear salida
    salida = formatear(resultado)
    
    return salida
```

## Ejemplo: Sistema de Biblioteca

```
Módulo de Entrada
  - obtener_titulo()
  - obtener_autor()
  - obtener_isbn()

Módulo de Lógica
  - validar_libro()
  - existe_libro()
  - agregar_libro()

Módulo de Salida
  - mostrar_catalogo()
  - mostrar_mensaje()
```

## Checklist de Modularidad

- [ ] Cada función hace UNA cosa
- [ ] El nombre describe qué hace
- [ ] Parámetros claros
- [ ] Retorno consistente
- [ ] Menos de 20 líneas
- [ ] Reutilizable
- [ ] Fácil de probar

