# Proyecto Único - Guía y Brief

## Objetivo

Desarrollar una aplicación completa que:
- Soluciona un problema real o educativo
- Usa diseño modular (funciones bien organizadas)
- Es completamente funcional
- Puede ser presentada en 5-10 minutos

## Requisitos Mínimos

### Funcionales
- [ ] Mínimo 5-10 funciones bien diseñadas
- [ ] Entrada de usuario clara
- [ ] Procesamiento de datos
- [ ] Salida clara y formateada
- [ ] Manejo de errores básico

### De Calidad de Código
- [ ] Nombres descriptivos
- [ ] Comentarios explicativos
- [ ] Docstrings en funciones
- [ ] Código legible y bien indentado
- [ ] Sin variables globales innecesarias

### De Presentación
- [ ] Funciona sin errores
- [ ] Demostración clara
- [ ] Explicación de módulos
- [ ] Código comentado

## Ideas de Proyectos

### 1. Sistema de Biblioteca
Gestiona libros, préstamos y devoluciones.
```
Funciones:
- crear_biblioteca()
- agregar_libro()
- prestar_libro()
- devolver_libro()
- listar_disponibles()
```

### 2. Gestor de Películas
Administra una colección de películas.
```
Funciones:
- crear_coleccion()
- agregar_pelicula()
- buscar_pelicula()
- calificar_pelicula()
- mostrar_mejores()
```

### 3. Aplicación de Tareas (TODO)
Sistema de tareas con prioridades.
```
Funciones:
- crear_tareas()
- agregar_tarea()
- marcar_completada()
- listar_pendientes()
- listar_por_prioridad()
```

### 4. Tienda en Línea
Sistema de carrito de compras.
```
Funciones:
- crear_catalogo()
- agregar_al_carrito()
- calcular_total()
- aplicar_descuento()
- generar_recibo()
```

### 5. Sistema de Calificaciones
Gestor de notas y reportes.
```
Funciones:
- crear_clase()
- agregar_estudiante()
- registrar_calificacion()
- calcular_promedio()
- generar_reporte()
```

### 6. Calculadora Avanzada
Más que suma/resta.
```
Funciones:
- expresion_a_numeros()
- validar_expresion()
- calcular()
- historial()
- estadisticas()
```

## Estructura Recomendada

```
proyecto_unico.py
├─ Sección 1: Funciones de Entrada
├─ Sección 2: Funciones de Procesamiento
├─ Sección 3: Funciones de Salida
├─ Sección 4: Funciones de Utilidad
└─ Sección 5: Programa Principal

Ejemplo:
def obtener_...()
def agregar_...()
def calcular_...()
def mostrar_...()
def main():
    ...
if __name__ == "__main__":
    main()
```

## Pasos de Desarrollo

1. **Planificación**: Define las funciones necesarias
2. **Prototipo**: Escribe funciones básicas
3. **Integración**: Conecta las funciones
4. **Pruebas**: Prueba con diferentes casos
5. **Pulido**: Mejora presentación y errores
6. **Documentación**: Agrega comentarios y docstrings

## Rúbrica de Evaluación

### Funcionalidad (40%)
- ¿El programa funciona correctamente?
- ¿Maneja casos especiales?
- ¿No tiene errores?

### Diseño Modular (30%)
- ¿Las funciones están bien diseñadas?
- ¿Cada una tiene una responsabilidad clara?
- ¿Son reutilizables?

### Código (20%)
- ¿Es legible y bien comentado?
- ¿Tiene nombres descriptivos?
- ¿Está bien estructurado?

### Presentación (10%)
- ¿Se entiende la demostración?
- ¿Se explica claramente?

