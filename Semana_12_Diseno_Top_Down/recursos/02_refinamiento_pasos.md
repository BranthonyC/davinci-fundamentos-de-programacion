# Recurso: Refinamiento Paso a Paso

## Iteración 1: Estructura General
```python
def aplicacion():
    # Esqueleto del programa
    pass
```

## Iteración 2: Flujo Principal
```python
def aplicacion():
    datos = crear_datos()
    
    while True:
        menu()
        opcion = input()
        
        if opcion == "1":
            procesar_entrada(datos)
        elif opcion == "2":
            mostrar_datos(datos)
        elif opcion == "3":
            break
```

## Iteración 3: Funciones Principales
```python
def procesar_entrada(datos):
    entrada = obtener_entrada()
    dato_procesado = procesar(entrada)
    datos.append(dato_procesado)

def mostrar_datos(datos):
    for dato in datos:
        print(dato)
```

## Iteración 4: Implementación Completa
Todos los detalles implementados y probados.

## Checklist de Refinamiento
- [ ] Estructura clara
- [ ] Flujo lógico
- [ ] Funciones principales
- [ ] Manejo de errores
- [ ] Documentación
- [ ] Pruebas completadas

