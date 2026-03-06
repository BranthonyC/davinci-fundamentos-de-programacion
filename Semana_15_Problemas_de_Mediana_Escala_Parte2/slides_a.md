# Problemas de Mediana Escala - Parte 2A

## Slide 1: Consolidación de Conceptos
- **Parte 1**: Análisis, diseño, estructura de datos, CRUD
- **Parte 2**: Implementación, pruebas, refinamiento, documentación
- Ahora implementamos lo que diseñamos
- Validamos que funciona correctamente
- Mejoramos la experiencia del usuario

## Slide 2: Ciclo de Desarrollo
```
Requisitos → Análisis → Diseño → Implementación → Pruebas → Documentación
     ↑                                                            ↓
     ←───────────────── Retroalimentación ────────────────────←
```

## Slide 3: Implementación Cuidadosa
- Comenzar con funciones básicas
- Probar cada función por separado
- Integrar progresivamente
- Realizar pruebas integrales
- Refinar según resultado

## Slide 4: Pruebas Manuales
```
Para cada función:
1. Prueba con caso normal
2. Prueba con caso límite
3. Prueba con entrada inválida
4. Verifica que el error sea capturado
5. Verifica resultado es correcto
```

## Slide 5: Manejo de Errores
```python
try:
    # Código que puede fallar
    valor = int(input())
except ValueError:
    # Recuperación del error
    print("Debes ingresar un número")
```

Siempre preparado para cuando las cosas salgan mal.

## Slide 6: Persistencia de Datos
Opciones para guardar datos:
- En memoria (durante ejecución): Listas, diccionarios
- En archivo: JSON, CSV, TXT
- En base de datos: SQLite, MySQL

## Slide 7: Mejoras de Experiencia
- Mensajes claros y útiles
- Confirmaciones antes de acciones destructivas
- Validación en tiempo real
- Retroalimentación inmediata

## Slide 8: Documentación y Presentación
- Código comentado
- Docstrings en funciones
- README con instrucciones
- Manual de usuario
