# Recurso: Arquitectura de Computadoras

## Resumen Ejecutivo

La arquitectura de una computadora define cómo se organizan y conectan sus componentes. Entender esto es fundamental para comprender cómo funciona la programación.

## Componentes Hardware

### CPU (Procesador)
- **Función:** Ejecuta instrucciones
- **Velocidad:** GHz (Gigahertz) = miles de millones de operaciones por segundo
- **Tecnología:** 64-bit, Multi-core (múltiples núcleos)
- **Fabricantes:** Intel, AMD

### RAM (Memoria de Acceso Aleatorio)
- **Función:** Almacenamiento temporal y rápido
- **Característica:** Volátil (se borra al apagar)
- **Capacidad:** GB (Gigabytes) - típicamente 8GB, 16GB o más
- **Velocidad:** Mucho más rápida que el disco

### Almacenamiento
- **SSD (Solid State Drive):** Rápido, sin partes móviles, moderno
- **HDD (Hard Disk Drive):** Más lento, con partes móviles, capacidad mayor
- **Capacidad:** TB (Terabytes)
- **Función:** Almacenamiento permanente

## Jerarquía de Memoria

```
Más rápido      │  Registros CPU    │  muy rápido, 0.001 ns, capacidad ínfima
                │  Caché L1         │  rápido, 0.1 ns, KB
                │  Caché L2         │  medio, 1 ns, MB
                │  RAM              │  lento, 10 ns, GB
Más lento       │  SSD/HDD          │  muy lento, ms, TB
```

## El Von Neumann Architecture (Modelo Clásico)

```
┌─────────────────────────────────────────┐
│         Control Unit (CU)               │
│     (Controla el flujo de datos)        │
└─────────────────────────────────────────┘
        ↑                       ↓
        │                       │
┌──────────────┐    ┌───────────────────┐
│   RAM        │    │  Arithmetic Logic  │
│   (Memoria)  │    │  Unit (ALU)        │
└──────────────┘    │  (Cálculos)        │
        ↑           └───────────────────┘
        │
   CPU Registers
   (Almacenamiento 
   ultra-rápido)
```

## Ciclo de Ejecución

**Fetch-Decode-Execute-Store (FDES)**

1. **Fetch:** CU obtiene la siguiente instrucción de RAM
2. **Decode:** CU interpreta qué significa la instrucción
3. **Execute:** ALU realiza la operación (suma, resta, etc.)
4. **Store:** Resultado se guarda en RAM o Registros

## Bus de Datos

El "Bus" es como las carreteras de la computadora:
- **Bus de Datos:** Lleva datos entre componentes
- **Bus de Dirección:** Especifica dónde está el dato
- **Bus de Control:** Instruye a componentes qué hacer

**Analogía:** Si la computadora es una ciudad, el bus es el sistema de carreteras.

## Voltaje Eléctrico

Toda la computadora funciona con voltaje:
- **Voltaje Alto (5V):** Se interpreta como 1
- **Voltaje Bajo (0V):** Se interpreta como 0

**Todo es binario al final.**

## Referencia Rápida

| Componente | Función |
|---|---|
| CPU | Ejecuta instrucciones |
| RAM | Memoria temporal rápida |
| Caché | Memoria ultra-rápida dentro del CPU |
| Almacenamiento | Guarda permanentemente |
| Bus | Transporta datos |
| Fuente de Poder | Proporciona electricidad |
| Placa Madre | Conecta todo |

