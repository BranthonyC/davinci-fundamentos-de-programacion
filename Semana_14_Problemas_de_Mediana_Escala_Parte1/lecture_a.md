# Clase A: Problemas de Mediana Escala (Análisis) - Semana 14

## Características de Problemas de Mediana Escala

Los problemas de mediana escala tienen:
- **Múltiples módulos** (5-10 funciones)
- **Estructuras de datos** (listas, diccionarios)
- **Lógica compleja** pero manejable
- **Requerimientos claros**
- **Solución en 200-500 líneas de código**

## Caso de Estudio: Sistema de Gestión de Estudiantes

### Análisis del Problema

**¿Qué necesita el sistema?**
1. Gestionar una lista de estudiantes
2. Registrar calificaciones por materia
3. Calcular promedios
4. Generar reportes
5. Buscar estudiantes

**¿Qué datos necesitamos?**
```python
estudiante = {
    "id": 1,
    "nombre": "Juan",
    "email": "juan@example.com",
    "calificaciones": {
        "Matemáticas": 85,
        "Español": 90,
        "Historia": 78
    }
}
```

**¿Qué operaciones necesitamos?**
- Crear estudiante
- Agregar calificación
- Calcular promedio
- Listar estudiantes
- Buscar estudiante
- Eliminar estudiante
- Generar reportes

### Fase de Análisis

**Entrada (Input):**
- Datos del estudiante
- Calificaciones
- Comandos del usuario

**Procesamiento:**
- Validación de datos
- Cálculos de promedios
- Búsquedas
- Generación de reportes

**Salida (Output):**
- Confirmaciones
- Reportes formateados
- Mensajes de error

### Identificación de Módulos

```
Sistema de Estudiantes
├─ Módulo 1: Gestión de Datos
│  ├─ crear_estudiante()
│  ├─ obtener_estudiante()
│  ├─ eliminar_estudiante()
│  └─ listar_estudiantes()
│
├─ Módulo 2: Calificaciones
│  ├─ agregar_calificacion()
│  ├─ obtener_calificacion()
│  └─ actualizar_calificacion()
│
├─ Módulo 3: Cálculos
│  ├─ calcular_promedio()
│  ├─ calcular_promedio_clase()
│  └─ obtener_estado()
│
└─ Módulo 4: Reportes
   ├─ reportar_estudiante()
   ├─ reportar_clase()
   └─ reportar_estudiantes_riesgo()
```

## Otro Caso de Estudio: Sistema Bancario Simple

### Requisitos
- Crear cuentas bancarias
- Registrar transacciones
- Calcular intereses
- Generar estados de cuenta
- Transferencias entre cuentas

### Análisis
```
Datos de Cuenta:
- id
- titular
- saldo
- tipo_cuenta (ahorro/corriente)
- fecha_apertura
- transacciones (lista)

Operaciones:
- depositar()
- retirar()
- transferir()
- calcular_interes()
- obtener_estado()
```

## Pasos para Abordar Mediana Escala

1. **Entender el problema completamente**
   - Lee los requisitos 2-3 veces
   - Identifica qué es esencial

2. **Diseñar las estructuras de datos**
   - ¿Qué información necesito?
   - ¿Cómo la organizo?

3. **Identificar los módulos**
   - ¿Cuáles son los componentes principales?
   - ¿Cómo se relacionan?

4. **Listar las funciones necesarias**
   - ¿Qué operaciones necesito?
   - ¿Cuántas funciones aproximadamente?

5. **Crear el esqueleto del programa**
   - Estructura básica
   - Menú principal

---

**Próxima clase**: Diseño y comienzo de implementación.

