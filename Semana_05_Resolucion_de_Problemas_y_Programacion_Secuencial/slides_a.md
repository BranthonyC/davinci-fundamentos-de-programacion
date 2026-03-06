# Resolución de Problemas y Programación Secuencial

## Slide 1: Introducción a la Resolución de Problemas
- La programación es **resolver problemas** de forma sistemática
- Antes de escribir código → planificar la solución
- Metodologías ayudan a estructurar el pensamiento
- Evita código desorganizado y difícil de mantener
- **Objetivo**: Desarrollar un enfoque disciplinado

## Slide 2: Metodología de Polya (Adaptada)
**4 Pasos Fundamentales:**
1. **Comprender el Problema**: ¿Qué se pide? ¿Cuáles son los datos?
2. **Diseñar un Plan**: ¿Qué pasos seguir? ¿Cuál es el algoritmo?
3. **Ejecutar el Plan**: Implementar el código
4. **Verificar la Solución**: ¿Funciona correctamente? ¿Hay casos especiales?

## Slide 3: Paso 1 - Comprender el Problema
**Preguntas clave:**
- ¿Cuál es el objetivo principal?
- ¿Cuáles son los datos de entrada (input)?
- ¿Cuál es el resultado esperado (output)?
- ¿Hay restricciones o condiciones especiales?
- ¿Existen casos límite o excepciones?

**Ejemplo**: Convertir kilómetros a millas
- Entrada: cantidad en km
- Salida: cantidad en millas
- Fórmula: millas = km × 0.621371

## Slide 4: Paso 2 - Diseñar el Plan
**Pasos fundamentales:**
- Quebrar el problema en pasos más pequeños
- Escribir el algoritmo en pseudocódigo o diagrama
- Identificar operaciones matemáticas necesarias
- Decidir el orden de las instrucciones
- **No pensar en sintaxis Python aún**, solo en lógica

**Pseudocódigo Ejemplo (Conversor)**:
```
1. Solicitar valor en kilómetros
2. Multiplicar por 0.621371
3. Mostrar resultado
```

## Slide 5: Paso 3 - Ejecutar el Plan
**Implementación en Python:**
- Traducir el pseudocódigo a código Python
- Usar variables para almacenar datos
- Aplicar operaciones y cálculos
- Usar print() para mostrar resultados
- Seguir la indentación correcta

**Ejemplo**:
```python
km = float(input("Ingresa kilómetros: "))
millas = km * 0.621371
print(f"Resultado: {millas:.2f} millas")
```

## Slide 6: Paso 4 - Verificar la Solución
**Estrategias de validación:**
- Probar con casos normales (valores típicos)
- Probar con casos extremos (0, números muy grandes)
- Probar con casos especiales (negativos, decimales)
- Comparar con resultados conocidos
- Revisar si el resultado tiene sentido lógico

**Ejemplo**: ¿100 km = 62.14 millas? ✓ Correcto

## Slide 7: Programación Secuencial
- Instrucciones ejecutadas **una después de otra**
- Orden es **crítico**: cambiar orden cambia resultado
- Flujo de control es **lineal**: inicio → fin
- Cada línea se ejecuta una sola vez
- Fundamental para programas simples

**Patrón Básico**:
```
1. Entrada de datos
2. Procesamiento
3. Salida de datos
```

## Slide 8: Mejores Prácticas
- ✓ Planifica antes de programar
- ✓ Usa nombres descriptivos para variables
- ✓ Añade comentarios explicativos
- ✓ Prueba tu código con varios valores
- ✓ Si funciona → celebra tu éxito y aprende
- ✗ No copies código sin entender
- ✗ No saltes la fase de diseño
- ✗ No dejes de validar tu solución
