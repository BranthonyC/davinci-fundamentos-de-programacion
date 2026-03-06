# Herramientas de Enseñanza para Programación en Vivo

Este documento describe las herramientas de código abierto recomendadas para enseñanza de programación con **LIVE CODING** - donde el profesor programa el algoritmo EN PANTALLA mientras los estudiantes observan e interactúan.

---

## 1. Python Tutor (pythontutor.com)

### ¿Qué es?
Visualiza la ejecución de código Python paso a paso, mostrando exactamente cómo cambian las variables en memoria. Los estudiantes ven cada línea ejecutarse con los valores actualizándose en tiempo real.

### ¿Cómo usarlo en clase?
1. Escribe o pega el código en Python Tutor
2. Presiona "Visualize Execution"
3. Avanza paso a paso con los botones de control
4. Los estudiantes ven las variables y su contenido cambiar en vivo

### Mejor para:
- Mostrar cómo las variables cambian dentro de loops
- Entender el flujo de ejecución de funciones
- Visualizar listas y diccionarios en memoria
- Entender cómo se pasan argumentos a funciones

### URL: https://pythontutor.com/
### Recomendación: Abre en una pestaña, escribe el código en Thonny y luego cópialo a Python Tutor para mostrar la ejecución

---

## 2. Mermaid (mermaid.live)

### ¿Qué es?
Herramienta basada en texto para crear diagramas. Escribes la sintaxis y automáticamente se dibuja un diagrama. Perfecto para flowcharts y diagramas de algoritmos.

### ¿Cómo usarlo en clase?
1. Ve a mermaid.live
2. Escribe la sintaxis del diagrama (ej: flowchart TD)
3. Ves el diagrama renderizado instantáneamente a la derecha
4. Los estudiantes ven cómo se construye el flujo

### Mejor para:
- Diagramas de flujo de algoritmos
- Árboles de decisión (if/else)
- Visualizar estructura de loops
- Diagramas de clases y relaciones

### Características:
- URL: https://mermaid.live/
- Extensión VSCode: "Mermaid Preview" para previsualización
- GitHub renderiza archivos .mmd nativamente
- Puedes exportar a PNG/SVG

### Sintaxis rápida:
```
flowchart TD
    A[Inicio] --> B{Pregunta?}
    B -->|Sí| C[Acción A]
    B -->|No| D[Acción B]
    C --> E[Fin]
    D --> E
```

---

## 3. draw.io / diagrams.net

### ¿Qué es?
Herramienta de diagrama de código abierto con interfaz gráfica. Arrastra y suelta formas para crear diagramas complejos. Más flexible que Mermaid para diagramas visuales complejos.

### ¿Cómo usarlo en clase?
1. Ve a https://app.diagrams.net/
2. Arrastra formas del panel izquierdo
3. Conecta con líneas y flechas
4. Exporta como PNG o SVG para compartir

### Mejor para:
- Diagramas de arquitectura de hardware
- Diagramas UML complejos
- Cualquier diagrama personalizado con colores/estilos específicos
- Esquemas detallados

### Recursos:
- Online: https://app.diagrams.net/
- Aplicación de escritorio: https://github.com/jgraph/drawio-desktop

---

## 4. Flowgorithm (flowgorithm.org)

### ¿Qué es?
Editor visual de flowcharts que genera código Python automáticamente. Dibujas el diagrama de flujo y el programa lo convierte a código.

### ¿Cómo usarlo en clase?
1. Abre Flowgorithm
2. Dibuja el flowchart visualmente
3. Presiona "Export to Python"
4. Muestra cómo el diagrama se convierte en código

### Mejor para:
- Enseñar diseño de algoritmos visualmente ANTES de programar
- Mostrar a estudiantes cómo pasar de diagrama a código
- Entender la estructura antes de escribir

### URL: http://www.flowgorithm.org/

---

## 5. Thonny (thonny.org)

### ¿Qué es?
IDE Python diseñado para principiantes. Muestra un panel separado con todas las variables, sus valores y tipos. Incluye debugger paso a paso integrado.

### ¿Cómo usarlo en clase?
1. Escribe el código en Thonny
2. Presiona F5 o Run para ejecutar
3. Los estudiantes ven el panel de variables actualizarse en tiempo real
4. Usa el debugger para avanzar línea por línea

### Mejor para:
- Debugging en vivo mostrando variables
- Ver cómo cambian valores en loops
- Entender cómo funciona la ejecución secuencial
- Principiantes - interfaz simple

### Ventajas:
- Panel de variables clara
- Muestra el tipo de dato de cada variable
- Debugger integrado fácil de usar
- Herramienta completamente gratuita y open source

### URL: https://thonny.org/

---

## 6. Jupyter Notebook / JupyterLab

### ¿Qué es?
Cuadernos interactivos donde puedes escribir código, ejecutarlo celda por celda, y mezclar código con explicaciones en markdown. Perfecto para live coding con narración.

### ¿Cómo usarlo en clase?
1. Abre Jupyter Notebook
2. Escribe código en celdas
3. Presiona Shift+Enter para ejecutar cada celda
4. Escribe markdown entre celdas para explicaciones
5. Los estudiantes siguen el flujo de arriba a abajo

### Mejor para:
- Live coding con explicaciones entre bloques de código
- Mostrar código + salida + explicaciones en un documento
- Ejecutar código en partes (celda por celda)
- Documentar las lecciones para que estudiantes las revisen después

### URL: https://jupyter.org/

---

## 7. Excalidraw (excalidraw.com)

### ¿Qué es?
Pizarra virtual para dibujar con estilo de mano alzada. Como una pizarra blanca digital pero en línea. Permite dibujar libremente, escribir, hacer formas informales.

### ¿Cómo usarlo en clase?
1. Ve a excalidraw.com
2. Dibuja mientras explicas conceptos
3. Los estudiantes ven tu razonamiento dibujado en vivo
4. Guarda o exporta como PNG

### Mejor para:
- Explicar conceptos de forma visual sin formalidad
- Bosquejos rápidos durante la clase
- Mostrar el proceso de pensamiento
- Interacción más orgánica que diagramas formales

### URL: https://excalidraw.com/

---

## Flujo de Trabajo de Live Coding Recomendado

Este es el flujo que los profesores deben seguir para máxima efectividad:

### Antes de Clase
1. Abre el diagrama (Mermaid/draw.io) - enseña el algoritmo visualmente
2. Abre la plantilla de live_coding en Thonny
3. Ten Python Tutor listo en otra pestaña
4. Verifica que el código funciona (sin mostrar a estudiantes)

### Durante Clase
1. **Fase 1 - Explicación**: Muestra el diagrama en Mermaid/draw.io
   - Explica cada paso del algoritmo
   - Señala las decisiones y loops
   - Conecta conceptos teóricos a pasos concretos

2. **Fase 2 - Codificación en Vivo**: Abre Thonny con la plantilla
   - PASO 1: Escribe la estructura básica
   - PASO 2: Añade la lógica principal
   - PASO 3: Añade detalles y casos especiales
   - Explica CADA línea mientras escribes
   - Pregunta a estudiantes "¿Qué creen que pasa ahora?"

3. **Fase 3 - Visualización**: Copia el código a Python Tutor
   - Ejecuta paso a paso
   - Señala cómo cambian las variables
   - Responde preguntas

4. **Fase 4 - Pruebas**: Ejecuta con diferentes inputs
   - Prueba casos normales
   - Prueba casos extremos
   - Muestra por qué funciona o no

### Después de Clase
- Comparte el archivo .py completado
- Los estudiantes pueden revisar en su propia máquina
- Corre en Python Tutor para entender paso a paso

---

## Sintaxis Rápida de Mermaid para Flowcharts

### Estructura básica:
```mermaid
flowchart TD
    A[Paso] --> B{Decisión?}
    B -->|Sí| C[Acción Sí]
    B -->|No| D[Acción No]
```

### Elementos:
- `[Rectángulo]` - Proceso normal
- `{Rombo}` - Decisión (if/else)
- `(Óvalo)` - Inicio/Fin
- `[[Rectángulo doble]]` - Subproceso
- `[|Paralelogramo|]` - Entrada/salida
- `[(Cilindro)]` - Base de datos

### Conexiones:
- `A --> B` - Flecha normal
- `A -->|Etiqueta| B` - Flecha con etiqueta
- `A -->|Sí| B` - Para decisiones
- `A --> B --> C` - Encadenado

### Ejemplo completo - Algoritmo de selección:
```mermaid
flowchart TD
    A[Inicio] --> B["Leer tres números: a, b, c"]
    B --> C{a > b?}
    C -->|Sí| D{a > c?}
    C -->|No| E{b > c?}
    D -->|Sí| F["Mayor es a"]
    D -->|No| G["Mayor es c"]
    E -->|Sí| H["Mayor es b"]
    E -->|No| I["Mayor es c"]
    F --> J[Fin]
    G --> J
    H --> J
    I --> J
```

---

## Recomendaciones por Tipo de Contenido

| Contenido | Herramienta Principal | Herramienta Secundaria |
|-----------|----------------------|----------------------|
| Algoritmos simples | Mermaid | Python Tutor |
| Debugging | Thonny | Python Tutor |
| Explicación visual | Excalidraw | draw.io |
| Código complejo | Jupyter Notebook | Thonny |
| Diagramas arquitectura | draw.io | Mermaid |
| Primeros pasos | Thonny + Mermaid | Python Tutor |

---

## Configuración de Pantalla Recomendada

Para live coding efectivo en clase:

1. **Monitor 1 (Proyector)**: Thonny o VSCode en modo fullscreen
   - Aumenta tamaño de fuente a 18-24pt
   - Tema oscuro (Dracula/One Dark) para menos cansancio visual
   - Muestra línea de números

2. **Monitor 2 (Tu pantalla de profesor)**:
   - Diagrama (Mermaid/draw.io)
   - Python Tutor para verificar
   - Notas con pasos de codificación

3. **Sonido**: Conecta micrófono para que estudiantes escuchen tus explicaciones

---

## Instalación Local

### Thonny
- Windows/Mac/Linux: https://thonny.org/
- Descarga el instalador, ejecuta
- Listo para usar sin configuración adicional

### Jupyter Notebook
```bash
pip install jupyter
jupyter notebook
```

### VSCode (opcional, si prefieres a Thonny)
- Descarga desde https://code.visualstudio.com/
- Instala extensión "Python" de Microsoft
- Instala extensión "Python Tutor" para visualización

### Herramientas Online (sin instalación)
- Python Tutor: pythontutor.com
- Mermaid: mermaid.live
- draw.io: app.diagrams.net
- Excalidraw: excalidraw.com
- Flowgorithm: flowgorithm.org

---

## Notas de Enseñanza

1. **Velocidad**: Escribe MÁS LENTAMENTE que lo normal. Los estudiantes necesitan tiempo para anotar.

2. **Narración**: Explica cada línea MIENTRAS escribes, no después.

3. **Puntos de parada**: Detente después de cada paso lógico y pregunta "¿Alguien tiene preguntas?"

4. **Errores**: Si cometes un error EN VIVO (lo que es muy educativo), arréglalo mostrando cómo debuggear.

5. **Interacción**: Pide a estudiantes que predigan qué pasará ANTES de ejecutar.

6. **Documentación**: Los archivos .py tienen comentarios explicativos para que estudiantes puedan revisar después.

