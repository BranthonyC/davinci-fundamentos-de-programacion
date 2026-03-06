# Diapositivas: Refinamiento Paso a Paso - Semana 12

## Diapositiva 1: Refinamiento Iterativo
```
Versión 1: Estructura
  ↓
Versión 2: Detalles
  ↓
Versión 3: Completo
  ↓
Versión 4: Pulido
```

---

## Diapositiva 2: Versión 1 - Bosquejo
```python
def sistema():
    # TODO: implementar
    pass
```

---

## Diapositiva 3: Versión 2 - Estructura
```python
def sistema():
    while True:
        opcion = obtener_opcion()
        
        if opcion == "1":
            tarea1()
        elif opcion == "2":
            tarea2()
        elif opcion == "3":
            break
```

---

## Diapositiva 4: Versión 3 - Funciones
```python
def tarea1():
    entrada = obtener_entrada()
    resultado = procesar(entrada)
    mostrar(resultado)

def tarea2():
    datos = obtener_datos()
    validar(datos)
    guardar(datos)
```

---

## Diapositiva 5: Estructuras de Datos
```python
# Definir qué datos necesita

objeto = {
    "id": 1,
    "nombre": "ejemplo",
    "datos": [],
    "estado": True
}
```

---

## Diapositiva 6: Implementación Completa
```python
def crear_objeto():
    return {"id": 1, "nombre": "", "datos": []}

def procesar_objeto(objeto):
    # Lógica completa aquí
    return objeto

def mostrar_objeto(objeto):
    # Formato para mostrar
    pass
```

---

## Diapositiva 7: Ciclo de Refinamiento
```
Diseño → Implement → Prueba → Mejora
                              ↑
                              │
                        Repite conforme necesario
```

---

## Diapositiva 8: Niveles de Detalle
```
Alto nivel:
  procesar_clase()

Medio nivel:
  procesar_estudiante()
  calcular_promedio()

Bajo nivel:
  sumar_calificaciones()
  dividir_por_cantidad()
```

---

## Diapositiva 9: Buenas Prácticas
```
✓ Comienza simple
✓ Itera gradualmente
✓ Prueba frecuentemente
✓ Refactoriza
✓ Documenta
```

---

## Diapositiva 10: Ejemplo - Sistema de Biblioteca
```
Fase 1: Estructura general
Fase 2: Módulos principales
Fase 3: Funciones específicas
Fase 4: Implementación completa
Fase 5: Pruebas y refinamiento
```

