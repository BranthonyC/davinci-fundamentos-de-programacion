# Problemas de Mediana Escala - Parte 1

## Slide 1: ¿Qué es "Mediana Escala"?
- **Pequeña escala**: 1-10 funciones, lógica simple
- **Mediana escala**: 10-20 funciones, múltiples módulos, datos complejos
- **Gran escala**: 100+ funciones, arquitectura compleja, equipos grandes
- **Características mediana escala**:
  - Múltiples tipos de datos
  - Operaciones CRUD (Create, Read, Update, Delete)
  - Persistencia de datos (listas, diccionarios)
  - Interfaz de usuario más rica

## Slide 2: Fases del Diseño
1. **Análisis**: Entender requisitos
2. **Diseño**: Planificar estructura
3. **Implementación**: Escribir código
4. **Pruebas**: Validar funcionalidad
5. **Documentación**: Explicar cómo usar

## Slide 3: Estructura de Datos Complejas
**Necesitamos almacenar múltiples datos juntos**

```python
# Estudiante: Nombre, matrícula, edad, notas
estudiante = {
    'nombre': 'Juan',
    'matricula': '2024001',
    'edad': 20,
    'notas': [85, 90, 78]
}

# Lista de estudiantes
estudiantes = [estudiante1, estudiante2, ...]
```

## Slide 4: Operación CRUD
- **CREATE**: Añadir nuevo registro
- **READ**: Buscar/ver registros
- **UPDATE**: Modificar datos
- **DELETE**: Eliminar registro

```python
# CREATE: Añadir estudiante
def agregar_estudiante(lista, estudiante):
    lista.append(estudiante)

# READ: Buscar estudiante
def buscar_estudiante(lista, id):
    for est in lista:
        if est['id'] == id:
            return est

# UPDATE: Actualizar
def actualizar_estudiante(lista, id, datos):
    estudiante = buscar_estudiante(lista, id)
    if estudiante:
        estudiante.update(datos)

# DELETE: Eliminar
def eliminar_estudiante(lista, id):
    for i, est in enumerate(lista):
        if est['id'] == id:
            lista.pop(i)
```

## Slide 5: Menú Interactivo
Permite al usuario elegir qué hacer:

```python
def menu_principal():
    while True:
        print("1. Agregar")
        print("2. Ver lista")
        print("3. Buscar")
        print("4. Modificar")
        print("5. Eliminar")
        print("6. Salir")
```

## Slide 6: Validación Robusta
Verificar entrada en múltiples niveles:

```python
def obtener_numero_valido(minimo, maximo):
    while True:
        try:
            valor = int(input("Ingresa número: "))
            if minimo <= valor <= maximo:
                return valor
            print(f"Debe estar entre {minimo} y {maximo}")
        except ValueError:
            print("Debe ser un número entero")
```

## Slide 7: Organización del Código
```
1. Constantes y configuración
2. Funciones de validación
3. Funciones CRUD
4. Funciones de presentación
5. Función main() orquestadora
6. Punto de entrada
```

## Slide 8: Mejores Prácticas
- ✓ Separar lógica de datos de presentación
- ✓ Funciones pequeñas y enfocadas
- ✓ Manejo de errores en todos los niveles
- ✓ Documentación clara
- ✓ Pruebas manuales exhaustivas
- ✗ No mezclar lógica con presentación
- ✗ No hacer funciones gigantes
- ✗ No asumir que entrada es válida
