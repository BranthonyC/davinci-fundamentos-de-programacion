# Reto Clase A - Mapa Mental de tu Computadora

## Tiempo estimado: 25 minutos
## Herramienta recomendada: Thonny, VSCode, editor de texto

## Descripción

En esta clase, vamos a explorar la estructura física de la computadora que usamos todos los días. Muchos estudiantes nunca han visto el "corazón" de su máquina. Este reto te ayudará a entender qué hay dentro de tu computadora y cómo se comunican los componentes.

Los componentes principales de una computadora son:
- **CPU (Procesador)**: El cerebro de la computadora, ejecuta instrucciones
- **RAM (Memoria)**: Almacenamiento temporal, muy rápido pero se borra al apagar
- **Almacenamiento (Disco Duro/SSD)**: Guarda datos permanentemente
- **Motherboard**: Conecta todos los componentes
- **GPU (Tarjeta Gráfica)**: Procesa gráficos
- **Fuente de Poder**: Energía para todo

## Guión para el Profesor (Live Coding)

### Paso 1: Abre tu computadora mentalmente
Di: "Imaginemos que abrimos mi computadora. ¿Qué ves?" Dibuja un diagrama simple en Excalidraw o dibuja en una pizarra.

### Paso 2: Crea una tabla de especificaciones
Di: "Vamos a crear una tabla que muestre qué especificaciones tiene MI computadora específicamente." Abre un archivo Python y crea una estructura de datos.

### Paso 3: Coloca los datos de TU máquina
Abre la terminal (cmd, powershell, bash) y muestra cómo ver las especificaciones:
- En Windows: `systeminfo`
- En Mac: Ver Información del Sistema
- En Linux: `neofetch` o `lscpu`

### Paso 4: Crea variables con cada especificación
Escribe en Python: variables para CPU, RAM, etc. con los valores reales.

### Paso 5: Imprime un "mapa mental" estructurado
Usa `print()` con formato para mostrar la estructura de forma clara y visual.

### Paso 6: Muestra cómo Python puede acceder a esta información
Ejecuta el código y muestra que Python entiende y puede manipular esta información.

## Código Inicio (escribir esto primero en vivo)

```python
# CLASE EN VIVO - Semana 1, Clase A
# Tema: Estructura de la Computadora - Nuestro Primer Mapa Mental
# Herramienta: Thonny o VSCode

# === PASO 1 ===
# Definimos las características de mi computadora
# Cada una es una VARIABLE - guarda un dato

procesador = "Intel Core i7-12700K"
velocidad_ghz = 3.6  # Gigahertz
nucleos = 12

# === PASO 2 ===
# Memoria RAM - cuánto espacio temporal tienen mis programas

ram_gb = 32
tipo_ram = "DDR5"

# === PASO 3 ===
# Almacenamiento permanente

disco_tb = 1.0  # Tamaño en terabytes
tipo_disco = "SSD NVMe"

# === PASO 4 ===
# Sistema operativo

os = "Windows 11"
os_bits = 64

# === PASO 5 ===
# Ahora imprimimos la información de forma bonita

print("=" * 50)
print("MAPA MENTAL DE MI COMPUTADORA")
print("=" * 50)

print("\nPROCESADOR:")
print(f"  - Modelo: {procesador}")
print(f"  - Velocidad: {velocidad_ghz} GHz")
print(f"  - Núcleos: {nucleos}")

print("\nMEMORIA (RAM):")
print(f"  - Capacidad: {ram_gb} GB")
print(f"  - Tipo: {tipo_ram}")

print("\nALMACENAMIENTO:")
print(f"  - Capacidad: {disco_tb} TB")
print(f"  - Tipo: {tipo_disco}")

print("\nSISTEMA OPERATIVO:")
print(f"  - Sistema: {os}")
print(f"  - Bits: {os_bits}-bit")

print("\n" + "=" * 50)
```

## Solución Esperada

```python
# CLASE EN VIVO - Semana 1, Clase A
# Tema: Estructura de la Computadora - Nuestro Primer Mapa Mental
# Herramienta: Thonny o VSCode

# === PASO 1 ===
# Definimos las características de mi computadora
# Cada una es una VARIABLE - guarda un dato

procesador = "Intel Core i7-12700K"
velocidad_ghz = 3.6  # Gigahertz
nucleos = 12

# === PASO 2 ===
# Memoria RAM - cuánto espacio temporal tienen mis programas

ram_gb = 32
tipo_ram = "DDR5"

# === PASO 3 ===
# Almacenamiento permanente

disco_tb = 1.0  # Tamaño en terabytes
tipo_disco = "SSD NVMe"

# === PASO 4 ===
# Sistema operativo

os = "Windows 11"
os_bits = 64

# === PASO 5 ===
# Ahora imprimimos la información de forma bonita

print("=" * 50)
print("MAPA MENTAL DE MI COMPUTADORA")
print("=" * 50)

print("\nPROCESADOR:")
print(f"  - Modelo: {procesador}")
print(f"  - Velocidad: {velocidad_ghz} GHz")
print(f"  - Núcleos: {nucleos}")

print("\nMEMORIA (RAM):")
print(f"  - Capacidad: {ram_gb} GB")
print(f"  - Tipo: {tipo_ram}")

print("\nALMACENAMIENTO:")
print(f"  - Capacidad: {disco_tb} TB")
print(f"  - Tipo: {tipo_disco}")

print("\nSISTEMA OPERATIVO:")
print(f"  - Sistema: {os}")
print(f"  - Bits: {os_bits}-bit")

print("\n" + "=" * 50)

# === PASO 6 (AVANZADO) ===
# Podemos usar type() para ver qué tipo es cada variable

print("\n\nTIPOS DE DATOS:")
print(f"procesador es tipo: {type(procesador)}")
print(f"velocidad_ghz es tipo: {type(velocidad_ghz)}")
print(f"nucleos es tipo: {type(nucleos)}")
print(f"ram_gb es tipo: {type(ram_gb)}")
print(f"os_bits es tipo: {type(os_bits)}")

# === PASO 7 (INTERACTIVO) ===
# Pedimos al estudiante que ingrese su propia computadora

print("\n\nAhora es tu turno. ¿Cuáles son las especificaciones de TU computadora?")
tu_procesador = input("¿Cuál es tu procesador? (ejemplo: AMD Ryzen 5): ")
tu_ram = input("¿Cuánta RAM tienes? (solo número): ")

tu_ram = int(tu_ram)  # Convertir el texto a número

print(f"\nTu computadora tiene {tu_ram}GB de RAM y procesador {tu_procesador}")
```

## Preguntas para la Clase

1. **¿Por qué crees que la RAM es mucho más rápida que el disco duro, pero no guardamos todo en RAM?**
   - Respuesta esperada: Porque la RAM es cara y se borra al apagar. El disco duro es más barato y permanente.

2. **¿Qué pasaría si tu computadora solo tuviera 1GB de RAM y quisieras ejecutar 5 programas simultáneamente?**
   - Respuesta esperada: Sería muy lenta, tendría que usar disco como "memoria virtual", lo cual es mucho más lento.

3. **El procesador ejecuta instrucciones. ¿A qué velocidad está ejecutando instrucciones el tuyo?**
   - (Busca en los datos que encontraste) Está ejecutando aproximadamente 3.6 mil millones de instrucciones por segundo.

4. **¿Es mejor un procesador con menos núcleos pero más rápido, o más núcleos pero menos rápido?**
   - Respuesta esperada: Depende del programa. Programas multihilo quieren muchos núcleos; tareas simples quieren velocidad.

5. **¿Cuál es el cuello de botella (parte más lenta) en TU computadora?**
   - Deja que piensen. Usualmente es el disco duro si no tienen SSD, o RAM si es poca cantidad.

## Variación Avanzada (si hay tiempo)

Si terminan rápido, pueden hacer esto:

### Reto Avanzado: Cuál es más rápido?

Crea un programa que compare dos computadoras:

```python
# Computadora del profesor
cpu_profe = "Intel Core i7"
ram_profe = 32
velocidad_profe = 3.6

# Computadora del estudiante
cpu_estudiante = input("Procesador: ")
ram_estudiante = int(input("RAM (GB): "))
velocidad_estudiante = float(input("Velocidad (GHz): "))

# Comparar
print("\nCOMPARACIÓN:")

if ram_profe > ram_estudiante:
    print(f"El profesor tiene más RAM: {ram_profe}GB vs {ram_estudiante}GB")
else:
    print(f"El estudiante tiene más RAM: {ram_estudiante}GB vs {ram_profe}GB")

if velocidad_profe > velocidad_estudiante:
    print(f"El procesador del profesor es más rápido: {velocidad_profe}GHz vs {velocidad_estudiante}GHz")
else:
    print(f"El procesador del estudiante es más rápido: {velocidad_estudiante}GHz vs {velocidad_profe}GHz")

# Calcular una "puntuación" simple
puntuacion_profe = ram_profe * velocidad_profe
puntuacion_estudiante = ram_estudiante * velocidad_estudiante

print(f"\nPuntuación del profesor: {puntuacion_profe}")
print(f"Puntuación del estudiante: {puntuacion_estudiante}")

if puntuacion_profe > puntuacion_estudiante:
    print("La computadora del profesor es más potente (según este cálculo simple)")
else:
    print("La computadora del estudiante es más potente (según este cálculo simple)")
```

