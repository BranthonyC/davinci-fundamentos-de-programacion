# Clase A: Estructura de la Computadora - Hardware, Software y Sistemas Operativos

## Introducción: ¿Cómo Piensa una Computadora?

Cuando tu computadora ejecuta un programa, ¿qué está sucediendo realmente? Para entender esto, debemos pensar en la computadora como una máquina que entiende un lenguaje muy particular. Pero antes de eso, tenemos que entender sus componentes físicos y cómo interactúan.

Imagina la computadora como un restaurante: el **hardware** son los ingredientes, las ollas, los hornos (los recursos físicos), el **software** es la receta (las instrucciones), y el **sistema operativo** es el chef que coordina todo.

---

## Parte 1: Hardware - Los Componentes Físicos

### ¿Qué es el Hardware?

El hardware son los componentes físicos de una computadora que puedes tocar. Son los "ingredientes" con los que trabajará tu programa.

### Componentes Principales

#### 1. **Procesador (CPU - Central Processing Unit)**
- Es el "cerebro" de la computadora
- Ejecuta instrucciones muy rápidamente (miles de millones por segundo)
- Los programas que escribes se convierten en instrucciones que el CPU ejecuta
- **Analogía:** Es como tu cerebro - recibe instrucciones y las procesa

#### 2. **Memoria RAM (Random Access Memory)**
- Almacenamiento temporal y rápido
- Guarda datos que el CPU necesita AHORA
- Cuando apaga la computadora, se borra todo (es volátil)
- Más RAM = más programas pueden ejecutarse simultáneamente
- **Analogía:** Es como tu escritorio - puedes tener varias cosas, pero tiene espacio limitado

#### 3. **Almacenamiento (Disco Duro / SSD)**
- Almacenamiento permanente
- Guarda archivos, programas, fotos, documentos
- Los datos persisten incluso cuando apagas la computadora
- Más lento que RAM, pero más capacidad
- **Analogía:** Es como un archivo de librería - guardas cosas para más tarde

#### 4. **Placa Madre (Motherboard)**
- Conecta todos los componentes
- Permite que CPU, RAM y almacenamiento se comuniquen
- **Analogía:** Es como el sistema nervioso que conecta órganos

#### 5. **Fuente de Poder**
- Proporciona electricidad a todos los componentes
- Sin ella, nada funciona
- **Analogía:** Es el corazón que bombea sangre

#### 6. **Dispositivos de Entrada/Salida (I/O)**
- **Entrada:** Teclado, ratón, micrófono, cámara (datos hacia la computadora)
- **Salida:** Monitor, altavoces, impresora (datos desde la computadora)
- Son como los sentidos y la voz de la computadora

---

## Parte 2: El Ciclo de Ejecución del CPU

Cuando ejecutas un programa, el CPU hace exactamente esto, una y otra vez, miles de millones de veces por segundo:

1. **FETCH (Buscar):** Obtener la siguiente instrucción de la memoria
2. **DECODE (Decodificar):** Entender qué significa esa instrucción
3. **EXECUTE (Ejecutar):** Hacer lo que dice la instrucción
4. **STORE (Guardar):** Guardar el resultado en memoria

Este ciclo es fundamental: **cada línea de código que escribes se convierte en instrucciones que el CPU ejecuta así.**

---

## Parte 3: Software - Las Instrucciones

### ¿Qué es el Software?

El software son las instrucciones que le dicen a la computadora qué hacer. Sin software, el hardware es solo metal y plástico inútil.

### Tipos de Software

#### 1. **Software de Sistema**
- Sistemas Operativos (Windows, macOS, Linux)
- Controladores (drivers) para dispositivos
- Programas de utilidad

#### 2. **Software de Aplicación**
- Programas que los usuarios usan directamente
- Navegadores web, editores de texto, juegos
- **Lo que vamos a escribir en este curso**

---

## Parte 4: Sistema Operativo (SO)

### ¿Qué es un Sistema Operativo?

El SO es un programa especial que actúa como intermediario entre el usuario/programas y el hardware. Gestiona todos los recursos.

### Funciones Principales del SO

1. **Gestión de Recursos**
   - Controla quién usa la CPU, la RAM, el almacenamiento
   - Asegura que los programas no se interfieran entre sí

2. **Interfaz de Usuario**
   - Permite interactuar con la computadora
   - Escritorio gráfico, línea de comandos

3. **Gestión de Archivos**
   - Organiza carpetas y archivos
   - Controla quién puede acceder a qué

4. **Gestión de Programas**
   - Inicia programas
   - Detiene programas
   - Asigna memoria

### Sistemas Operativos Comunes

- **Windows:** Desarrollado por Microsoft
- **macOS:** Desarrollado por Apple
- **Linux:** Sistema operativo de código abierto
- **Android/iOS:** Sistemas operativos móviles

---

## Parte 5: La Relación Hardware-Software

```
┌─────────────────────────────────────────┐
│          APLICACIONES (Tu Código)       │
├─────────────────────────────────────────┤
│      SISTEMA OPERATIVO (Windows/Linux)  │
├─────────────────────────────────────────┤
│         HARDWARE (CPU, RAM, Disco)      │
└─────────────────────────────────────────┘
```

**La clave:** Tu programa NO habla directamente con el hardware. Va a través del SO.

Cuando escribes código Python que dice "abre este archivo", Python pide al SO que lo haga, y el SO coordina con el hardware.

---

## Parte 6: El Ciclo de Vida de un Programa

Cuando ejecutas un programa:

1. **Carga:** El SO carga el programa en RAM
2. **Asignación:** Se asignan recursos (memoria, acceso a dispositivos)
3. **Ejecución:** El CPU ejecuta las instrucciones del programa
4. **Terminación:** El programa termina y libera recursos

---

## Resumen Visual: Analogía del Restaurante

| Concepto | Restaurante |
|----------|-------------|
| Hardware | Ingredientes, ollas, hornos, mesas |
| Software | Recetas |
| Sistema Operativo | El chef que coordina, gestiona ingredientes, asigna tareas |
| CPU | La persona que cocina |
| RAM | Mostrador de trabajo |
| Disco Duro | Despensa de almacenamiento |

---

## Puntos Clave para Recordar

1. **Hardware y Software trabajan juntos** - necesitas ambos
2. **El SO es el intermediario** - tus programas siempre hablan con el SO
3. **Todo es electricidad** - al final, todo son 0s y 1s
4. **Recursos limitados** - RAM, CPU, almacenamiento no son infinitos
5. **El ciclo Fetch-Decode-Execute es fundamental** - sucede billones de veces

---

## Preguntas para Reflexionar

- ¿Por qué la RAM se borra cuando apagas la computadora, pero el disco duro no?
- ¿Qué pasaría si ejecutas 50 programas simultáneamente en una computadora vieja?
- ¿Por qué los juegos requieren tanta RAM y procesador?

---

## Próxima Clase B

En la siguiente clase, aprenderemos cómo el software comunica con el hardware: **lenguajes de programación, compiladores e intérpretes**, y escribirás tu primer programa en Python.
