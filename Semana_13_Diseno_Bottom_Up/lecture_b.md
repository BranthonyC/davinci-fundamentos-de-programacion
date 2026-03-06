# Clase B: Top-Down vs Bottom-Up y Proyecto Único - Semana 13

## Comparación: Top-Down vs Bottom-Up

### Top-Down
**Cuándo usar:**
- Proyecto grande y bien definido
- Tienes clara la arquitectura
- Trabajo en equipo
- Requisitos bien especificados

**Ventajas:**
- Estructura clara
- Código organizado
- Escalable
- Fácil de mantener

**Desventajas:**
- Requiere buena planificación
- Puede ser inflexible
- Cambios pueden ser costosos

### Bottom-Up
**Cuándo usar:**
- Explorando el problema
- Necesitas componentes reutilizables
- Proyecto experimental
- Ya tienes librerías existentes

**Ventajas:**
- Código reutilizable
- Flexible
- Fácil de probar
- Iterativo

**Desventajas:**
- Requiere refactoring
- Estructura puede no ser clara
- Difícil de coordinar en equipo

## Enfoque Híbrido (Recomendado)

Combina lo mejor de ambos:

```python
# 1. Bottom-Up: Crear utilidades (reusables)
def validar_edad(edad):
    return 0 <= edad <= 150

def validar_email(email):
    return "@" in email

def calcular_promedio(numeros):
    return sum(numeros) / len(numeros)

# 2. Top-Down: Estructura general
def sistema_estudiantes():
    """Estructura general (Top-Down)"""
    estudiantes = []
    
    while True:
        opcion = mostrar_menu()
        
        if opcion == "1":
            agregar_estudiante(estudiantes)
        elif opcion == "2":
            mostrar_reportes(estudiantes)
        elif opcion == "3":
            break

# 3. Usar funciones reutilizables
def agregar_estudiante(estudiantes):
    """Usa funciones de validación (Bottom-Up)"""
    edad = int(input("Edad: "))
    
    if not validar_edad(edad):
        print("Edad inválida")
        return
    
    email = input("Email: ")
    
    if not validar_email(email):
        print("Email inválido")
        return
    
    estudiantes.append({"edad": edad, "email": email})
```

## Proyecto Único - Consideraciones

### Criterios para el Proyecto

**Funcionalidad:**
- Resuelve un problema real
- Mínimo 5-10 funciones
- Manejo de errores
- Entrada/salida clara

**Diseño:**
- Código modular
- Nombres descriptivos
- Comentarios explicativos
- Estructura lógica

**Presentación:**
- Funciona sin errores
- Demo clara
- Explicación de módulos
- Tiempo: 5-10 minutos

### Ideas Finales para Proyecto Único

1. **Sistema Escolar Completo**
   - Gestión de estudiantes
   - Registro de calificaciones
   - Cálculo de promedios
   - Reportes

2. **Aplicación de Películas**
   - Agregar películas
   - Calificar películas
   - Buscar por género
   - Listar mejores calificadas

3. **Sistema de Inventario Avanzado**
   - Categorías de productos
   - Control de stock
   - Alertas de bajo stock
   - Reportes de ventas

4. **Gestor de Eventos**
   - Crear eventos
   - Registrar asistentes
   - Generar listados
   - Estadísticas de eventos

5. **Sistema de Recetas**
   - Almacenar recetas
   - Listar por ingrediente
   - Calcular porciones
   - Imprimir receta

### Rúbrica Sugerida

| Criterio | Excelente | Bueno | Satisfactorio |
|----------|-----------|-------|---------------|
| **Funcionalidad** | Funciona perfectamente | Funciona con mínimos errores | Funciona con limitaciones |
| **Diseño** | Muy modular y claro | Modular y claro | Modular |
| **Código** | Excelente calidad | Buena calidad | Aceptable |
| **Presentación** | Excelente demo | Buena demo | Demo clara |

---

**Próximas semanas**: Problemas de mediana escala y presentación final.

