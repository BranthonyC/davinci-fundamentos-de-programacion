# Diapositivas: Preparación para Segunda Evaluación Parcial

## Diapositiva 1: Cronograma del Examen
```
Total: 2 horas (120 minutos)

Parte 1: Preguntas Teóricas
  - 20 minutos
  - 7 preguntas
  - Temas: conceptos fundamentales

Parte 2: Programación
  - 100 minutos
  - 3 problemas
  - Código completo funcional
```

---

## Diapositiva 2: Temas que Serán Evaluados
1. Variables y tipos de datos
2. Operadores y expresiones
3. Condicionales (if/elif/else)
4. Bucles (for, while)
5. Entrada/salida (input, print)
6. Integración de conceptos

---

## Diapositiva 3: Estructura Típica de un Problema
```
1. Entender el enunciado
   ↓
2. Identificar entrada y salida
   ↓
3. Diseñar la solución (pseudocódigo)
   ↓
4. Codificar en Python
   ↓
5. Probar con ejemplos
   ↓
6. Revisar y mejorar
```

---

## Diapositiva 4: Tipos de Problemas
```
Tipo A: Cálculos
- Input: números
- Output: resultado calculado
- Usa: aritmética, variables

Tipo B: Decisiones
- Input: datos
- Output: decisión/resultado basado en lógica
- Usa: if/elif/else

Tipo C: Repetición
- Input: cantidad o condición
- Output: múltiples resultados
- Usa: for/while

Tipo D: Combinado (el más común)
- Usa dos o más estructuras
```

---

## Diapositiva 5: Errores Comunes a Evitar
```
❌ Olvidar actualizar variables en bucles
❌ Usar = en vez de == para comparar
❌ Olvidar convertir input a int/float
❌ Bucles infinitos
❌ No validar entrada del usuario
❌ Código desorganizado o sin comentarios
```

---

## Diapositiva 6: Estrategia de Prueba
```
Para cada problema:
1. Prueba caso normal (valores típicos)
2. Prueba casos límite (valores mínimo/máximo)
3. Prueba casos especiales (0, valores negatives)
4. Verifica mensajes de salida

Ejemplo:
- Programa de calificaciones
  • Prueba: 85 (medio)
  • Prueba: 100 (máximo)
  • Prueba: 0 (mínimo)
  • Prueba: 59 vs 60 (límite importante)
```

---

## Diapositiva 7: Lectura y Entrada
```python
# Entrada de texto
nombre = input("Nombre: ")

# Entrada de número
edad = int(input("Edad: "))
altura = float(input("Altura en m: "))

# Validar entrada
numero = int(input("Número: "))
while numero < 0:
    print("Debe ser positivo")
    numero = int(input("Número: "))
```

---

## Diapositiva 8: Formato de Salida
```python
# Concatenación
print("Hola " + nombre)

# f-strings (recomendado)
print(f"Hola {nombre}, tienes {edad} años")

# Redondeo de decimales
print(f"Promedio: {promedio:.2f}")
```

---

## Diapositiva 9: Checklist de Examen
```
Antes de entregar:
☐ Mi código funciona sin errores
☐ Probé con múltiples ejemplos
☐ Las salidas son claras
☐ Mi código está comentado
☐ Usé nombres de variables descriptivos
☐ Validé entrada cuando fue necesario
☐ Leí todo el enunciado
```

---

## Diapositiva 10: Después del Examen
```
Espera feedback:
- Revisaremos problemas
- Discutiremos soluciones alternativas
- Aprenderemos de errores comunes
- Luego: Funciones (Semana 10)
```

