# Metodología de Polya para la Resolución de Problemas

## Biografía Breve

George Pólya (1887-1985) fue un matemático húngaro que desarrolló una metodología sistemática para resolver problemas matemáticos, aplicable también a programación.

## Los 4 Pasos de Pólya

### 1. COMPRENDER (Understanding)

**¿Qué significa comprender el problema?**
- Leer el problema con atención
- Identificar lo que se pide
- Distinguir lo conocido de lo desconocido

**Preguntas clave:**
- ¿Cuál es la incógnita? (¿Qué necesito hallar?)
- ¿Cuáles son los datos? (¿Qué información tengo?)
- ¿Cuál es la condición? (¿Hay restricciones?)
- ¿Es posible satisfacer la condición?
- ¿Es insuficiente, redundante o contradictorio?

**En Programación:**
- Especificar INPUT exacto
- Especificar OUTPUT exacto
- Identificar variables necesarias
- Determinar dominio de entrada válida

**Ejemplo (Conversor de Unidades):**
- INPUT: Un número en kilómetros
- OUTPUT: El número equivalente en millas
- FÓRMULA: millas = km × 0.621371
- RESTRICCIÓN: El input debe ser no-negativo

### 2. DISEÑAR UN PLAN (Devising a Plan)

**¿Qué significa tener un plan?**
- Saber cómo proceder
- Identificar la estrategia
- Considerar intentos previos con problemas similares

**Estrategias útiles:**
1. Buscar un problema relacionado más simple
2. Cambiar el problema ligeramente
3. Resolver parte del problema
4. Descomponerlo en subproblemas
5. Trabajar hacia atrás

**Formas de expresar el plan:**
- Pseudocódigo (mezcla de español e instrucciones)
- Diagrama de flujo
- Lista de pasos numerados
- Estructura jerárquica

**En Programación:**
```
ALGORITMO Conversor de Kilómetros a Millas:
1. Solicitar al usuario un valor en kilómetros
2. Almacenar en variable 'km'
3. Calcular millas = km * 0.621371
4. Mostrar el resultado con formato
5. Fin
```

**Ventajas del plan:**
- Claridad antes de programar
- Menos errores en implementación
- Fácil de comunicar a otros

### 3. EJECUTAR EL PLAN (Carrying Out the Plan)

**¿Qué significa ejecutar el plan?**
- Implementar el algoritmo en el lenguaje elegido
- Seguir el plan paso a paso
- Traducir pseudocódigo a código real

**Principios:**
- Ser paciente y meticuloso
- Verificar cada paso
- Comentar el código
- Si hay dificultad, volver al paso 1 o 2

**Implementación en Python:**
```python
# Entrada: solicitar kilómetros
km = float(input("Ingresa kilómetros: "))

# Procesamiento: convertir a millas
millas = km * 0.621371

# Salida: mostrar resultado
print(f"{km} km = {millas:.2f} millas")
```

**Checklist de implementación:**
- ¿Las variables están bien nombradas?
- ¿Los cálculos son correctos?
- ¿El código es legible?
- ¿Hay comentarios donde es necesario?

### 4. EXAMINAR LA SOLUCIÓN (Looking Back)

**¿Qué significa examinar?**
- Verificar que la solución es correcta
- Considerar mejoras
- Aprender del proceso

**Verificaciones importantes:**
- ¿El resultado satisface el problema original?
- ¿Se puede verificar la solución?
- ¿Se puede obtener el resultado de otro modo?
- ¿Se puede usar para un problema similar?

**Pruebas sugeridas:**
```
Test 1: km = 100
Resultado esperado: 62.14 millas
✓ Correcto

Test 2: km = 0
Resultado esperado: 0 millas
✓ Correcto

Test 3: km = -10 (caso especial)
¿Debería rechazarse o permitirse?
```

**Mejoras posibles:**
- Validar entrada (rechazar negativos si no tiene sentido)
- Manejar errores (si usuario ingresa texto)
- Mejorar formato de salida
- Agregar más conversiones

## Ventajas de la Metodología

1. **Sistematización**: Enfoque ordenado y repetible
2. **Prevención de errores**: Análisis antes de programar
3. **Comunicación**: Fácil explicar soluciones a otros
4. **Reutilización**: Patrones aplicables a otros problemas
5. **Confianza**: Saber que la solución es correcta

## Ejemplo Completo: Sistema de Calificaciones

### 1. Comprender
- INPUT: Tres notas (parcial1, parcial2, final)
- OUTPUT: Promedio y calificación literal (A/B/C/D/F)
- REGLA: Promedio = (P1*0.3 + P2*0.3 + F*0.4)
- RESTRICCIÓN: Notas entre 0 y 100

### 2. Diseñar
```
1. Solicitar las tres notas
2. Calcular promedio ponderado
3. Asignar letra según escala:
   A: 90-100
   B: 80-89
   C: 70-79
   D: 60-69
   F: 0-59
4. Mostrar promedio y letra
```

### 3. Ejecutar
```python
p1 = float(input("Parcial 1: "))
p2 = float(input("Parcial 2: "))
final = float(input("Examen Final: "))

promedio = (p1 * 0.3) + (p2 * 0.3) + (final * 0.4)

if promedio >= 90:
    letra = 'A'
elif promedio >= 80:
    letra = 'B'
# ... etc
```

### 4. Examinar
- ¿Suma de porcentajes = 100%? ✓
- ¿Criterios de letras son claros? ✓
- ¿Qué pasa con promedio = 80.5? → Letra B ✓

## Conclusión

Pólya proporciona un marco mental para resolver cualquier problema, desde matemáticas hasta programación. Dominarla te hará mejor programador.
