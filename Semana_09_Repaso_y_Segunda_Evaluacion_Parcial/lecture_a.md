# Clase A: Repaso General - Semanas 1-8

## Temas Cubiertos

### Módulo I: Fundamentos de Computación (Semana 1)
- Hardware: CPU, RAM, Almacenamiento
- Software: Programas e Instrucciones  
- Sistema Operativo: Gestor de Recursos
- Lenguajes de Programación: Alto vs Bajo Nivel
- Compiladores vs Intérpretes
- Python: Lenguaje Interpretado

### Módulo II: Algoritmos (Semanas 2-4)
- **Semana 2:** Definición, Características, Metodología
- **Semana 3:** Variables, Tipos de Datos (int, float, str, bool)
- **Semana 4:** Operadores de Comparación y Lógicos

### Módulo III: Resolución de Problemas (Semanas 5-8)
- **Semana 5:** Metodología Polya, Programación Secuencial
- **Semana 6:** Condicionales: if, elif, else
- **Semana 7:** Ciclo while: Repetición Controlada
- **Semana 8:** Ciclo for: Iteración sobre Secuencias

---

## Mini Quiz Repaso

### Pregunta 1: Hardware
¿Cuál es la función del RAM?
- A) Almacenamiento permanente
- B) Almacenamiento temporal rápido
- C) Procesar instrucciones
- D) Conectar componentes

**Respuesta: B**

### Pregunta 2: Algoritmo
¿Cuál es la diferencia entre algoritmo y programa?
- A) No hay diferencia
- B) Algoritmo es el plan, programa es el código
- C) Programa es más corto
- D) Algoritmo es solo pseudocódigo

**Respuesta: B**

### Pregunta 3: Tipos de Datos
¿Qué tipo es 3.14?
- A) int  B) float  C) str  D) bool

**Respuesta: B**

### Pregunta 4: Operadores
¿Cuál es True?
- A) 5 == "5"
- B) True and False
- C) (5 > 3) or (2 > 4)
- D) not False

**Respuesta: C y D**

### Pregunta 5: Programación
¿Cuál es la estructura de un programa?
- A) Solo salida
- B) Entrada y proceso
- C) Entrada, proceso, salida
- D) Solo proceso

**Respuesta: C**

---

## Errores Más Comunes Hasta Ahora

1. **Confundir = con ==**
   ```python
   if x = 5:  # ERROR
   if x == 5:  # CORRECTO
   ```

2. **Olvidar convertir input()**
   ```python
   edad = input("Edad: ")  # Es cadena
   edad = int(input("Edad: "))  # Es número
   ```

3. **Indentación en condicionales**
   ```python
   if x > 5:
   print(x)  # ERROR: falta indentación
   
   if x > 5:
       print(x)  # CORRECTO
   ```

4. **Ciclo infinito**
   ```python
   while True:
       # Si no hay break, corre forever
   ```

5. **No verificar condición de salida**
   ```python
   x = 0
   while x < 10:
       print(x)
       # x nunca cambia - infinito
   ```

---

## Consejos para el Parcial

1. **Lee completamente** el problema
2. **Diseña antes de codificar** con pseudocódigo
3. **Prueba con múltiples valores**
4. **Verifica sintaxis** cuidadosamente
5. **Documenta tu código** con comentarios

---

## Próxima Clase B

Evaluación Parcial II de Fundamentos de Programación.

