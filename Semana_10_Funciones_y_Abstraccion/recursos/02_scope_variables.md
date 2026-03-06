# Recurso: Scope y Variables

## Ámbito de Variables

### Local Scope
Una variable local existe solo dentro de una función.

```python
def funcion():
    x = 10  # local
    print(x)

funcion()   # 10
# print(x)  # Error - x no existe aquí
```

### Global Scope
Una variable global existe en todo el programa.

```python
x = 10  # global

def funcion():
    print(x)  # Puede acceder a x

funcion()  # 10
print(x)   # 10
```

### Modificar Variable Global
```python
contador = 0

def incrementar():
    global contador  # Declarar como global
    contador = contador + 1

incrementar()
print(contador)  # 1
```

## Regla de Resolución de Nombres (LEGB)

Python busca variables en este orden:
1. **L**ocal - función actual
2. **E**nclosing - función exterior
3. **G**lobal - módulo
4. **B**uilt-in - funciones built-in

```python
x = "global"

def exterior():
    x = "enclosing"
    
    def interior():
        x = "local"
        print(x)  # local
    
    interior()
    print(x)  # enclosing

exterior()
print(x)  # global
```

## Evitar Confusiones

Cuando posible, evita `global`:

```python
# Mal - usa global
contador = 0

def incrementar():
    global contador
    contador += 1

# Bien - usa parámetros
def incrementar(valor):
    return valor + 1

contador = incrementar(contador)
```

