# Clase B: Lenguajes de Programación, Traductores e Introducción a Python

## Introducción: El Problema de la Comunicación

¿Recuerdas del Ciclo de Ejecución? El CPU solo entiende **código de máquina**: instrucciones en binario (0s y 1s).

```
10110010 01100001  (esto es lo que entiende el CPU)
```

Pero nadie quiere escribir así. Por eso existen **lenguajes de programación**.

---

## Parte 1: Lenguajes de Programación

### ¿Qué es un Lenguaje de Programación?

Un lenguaje de programación es un sistema de símbolos y reglas que permite escribir instrucciones para que una computadora las entienda.

**Analogía:** Es como un idioma, pero con reglas más estrictas.

---

## Parte 2: Niveles de Lenguajes

### Nivel 1: Lenguajes de Bajo Nivel

#### Código de Máquina (Machine Code)
```
10110000 01100001  (suma 97 a un registro)
```
- Directamente ejecutable por el CPU
- Muy difícil de leer y escribir
- Específico de cada procesador
- **Nunca lo escribirás directamente**

#### Lenguaje Ensamblador (Assembly)
```assembly
MOV AX, 5
ADD AX, 3
```
- Versión legible del código de máquina
- Usa mnemonics (MOV, ADD, etc.)
- Todavía muy cerca del hardware
- **Usado en sistemas embebidos y optimización**

### Nivel 2: Lenguajes de Alto Nivel

Estos son los que escribirás:

#### Ejemplos de Lenguajes de Alto Nivel
- **Python** - Fácil de leer, muy popular, versátil
- **Java** - Robusto, usado en empresas
- **C++** - Poderoso, rápido, usado en sistemas
- **JavaScript** - Para web
- **C#** - Plataforma Microsoft

### La Ventaja de Alto Nivel

```python
# Python (Alto nivel)
resultado = 5 + 3
print(resultado)  # Imprime: 8
```

vs

```assembly
; Ensamblador (Bajo nivel)
MOV AX, 5
MOV BX, 3
ADD AX, BX
```

**Alto nivel es mucho más legible y productivo.**

---

## Parte 3: Traductores - Cómo el Código Llega al CPU

Aquí está el dilema: El CPU solo entiende código de máquina, pero nosotros escribimos en Python (o Java, C++, etc.).

**Solución: Traductores**

Hay dos tipos principales: **Compiladores** e **Intérpretes**.

---

## Tipo 1: Compiladores

### ¿Qué hace un Compilador?

Un compilador **traduce TODO el código** a código de máquina ANTES de ejecutarlo.

```
Código Fuente (Python) → COMPILADOR → Código Máquina → CPU ejecuta
```

### Proceso de Compilación

1. **Escritura:** Escribes tu código en un archivo
2. **Compilación:** El compilador lee TODO el archivo y traduce a código máquina
3. **Ejecución:** Se ejecuta el código compilado

### Ejemplo: Lenguaje C++

```cpp
#include <iostream>
using namespace std;

int main() {
    int x = 5 + 3;
    cout << x << endl;
    return 0;
}
```

Para ejecutar:
```bash
g++ programa.cpp -o programa  # Compilar
./programa                     # Ejecutar
```

### Ventajas de Compiladores
- Muy rápido en ejecución
- Detecta muchos errores antes de ejecutar
- Optimización de código posible

### Desventajas de Compiladores
- Más lento en desarrollo (compile + run)
- Código máquina es específico del sistema operativo
- Si cambias una línea, debes recompilar TODO

---

## Tipo 2: Intérpretes

### ¿Qué hace un Intérprete?

Un intérprete **traduce línea por línea** mientras ejecuta.

```
Código Fuente (Python) → INTÉRPRETE → Código Máquina → CPU ejecuta
                        (en tiempo real)
```

### Proceso de Interpretación

1. **Escritura:** Escribes tu código
2. **Ejecución:** El intérprete lee la primera línea
3. **Traducción:** Traduce esa línea a código máquina
4. **Ejecución:** Ejecuta esa línea
5. **Repetición:** Pasa a la siguiente línea

### Ejemplo: Python

```python
x = 5 + 3
print(x)  # Imprime: 8
```

Para ejecutar:
```bash
python programa.py
```

### Ventajas de Intérpretes
- Desarrollo más rápido (sin compilación)
- Lenguaje más flexible
- Errores se reportan mientras ejecutas
- Mismo código en Windows, Mac, Linux (portabilidad)

### Desventajas de Intérpretes
- Más lento en ejecución
- Usa más memoria
- Algunos errores se descubren tarde (en tiempo de ejecución)

---

## Comparación Visual

```
COMPILADOR                  INTÉRPRETE
─────────────────────────   ──────────────────────
┌─────────────┐             ┌──────────────┐
│ Código      │             │ Código       │
│ Fuente      │             │ Fuente       │
└──────┬──────┘             └──────┬───────┘
       │                           │
       ↓                           ↓
   Compilar (lento)           Ejecutar directamente
       │                      (lee línea por línea)
       ↓                           │
   Ejecutar (rápido)              ↓
   Una vez compilado        Interpreta sobre la marcha
```

---

## Parte 4: ¿Por qué Python?

### Python es un Lenguaje Interpretado

- **Fácil de aprender** - Sintaxis clara, parecida al inglés
- **Versátil** - Web, ciencia de datos, automatización, juegos
- **Popular** - Enorme comunidad de soporte
- **Productivo** - Escribes menos código para hacer lo mismo

### Python en el Mundo Real

- Google usa Python
- Spotify usa Python
- Netflix usa Python
- Científicos usan Python
- Hacker professionals usan Python

---

## Parte 5: Tu Primer Programa - Hola Mundo

### El Ritual de Programador

Cuando aprendes un lenguaje nuevo, lo primero que haces es escribir "Hola Mundo".

### Código Python

```python
print("Hola Mundo")
```

¡Así de simple! ¿Qué significa?

- `print` → Una función que envía texto a la pantalla
- `("Hola Mundo")` → El texto que queremos imprimir
- El SO se encarga de enviar eso al monitor

### Ejecutar el Programa

Opción 1: En Python IDLE (aplicación gráfica)
```
1. Abre Python IDLE
2. Copia el código
3. Presiona Enter
```

Opción 2: En terminal
```bash
python miprograma.py
```

Opción 3: En Google Colab (en línea, sin instalar)
```
1. Abre colab.research.google.com
2. Pega el código en una celda
3. Presiona Shift+Enter
```

### Resultado
```
Hola Mundo
```

---

## Parte 6: Las 5 Cosas que Todo Programador Debe Saber

1. **Hardware y Software son inseparables**
2. **Los lenguajes de programación traducen tus ideas a instrucciones**
3. **Los traductores (compiladores/intérpretes) hacen la magia posible**
4. **Python es interpretado - escribes y ejecutas**
5. **El SO siempre está en el medio coordinando**

---

## Resumen de Conceptos

| Concepto | Explicación |
|----------|-------------|
| Código Máquina | 0s y 1s que el CPU entiende |
| Lenguaje Alto Nivel | Python, Java, C++ (legible) |
| Compilador | Traduce TODO antes de ejecutar |
| Intérprete | Traduce línea por línea |
| Python | Lenguaje interpretado, fácil |

---

## Próximas Clases

- **Semana 2:** Algoritmos - cómo pensar antes de programar
- **Semana 3:** Variables y tipos de datos
- **Semana 4:** Operadores y lógica booleana

¡Bienvenido al mundo de la programación!

