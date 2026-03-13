# Semana 14 - Clase A: Problemas de Mediana Escala Parte 1

## Hook
**"Ahora vamos a construir algo que REALMENTE usarías como ingeniero: un estimador de costos de construcción completo."**

---

## Análisis del Problema: Estimador de Costos para Casa

### ¿Qué entrada necesito?
- Área total (m²)
- Número de pisos
- Zona sísmica (afecta especificaciones)
- Acabado (económico/medio/premium)

### ¿Qué debo calcular?
1. Cimientos
2. Columnas
3. Vigas
4. Losas
5. Paredes (muros)
6. Instalaciones (eléctrica, hidráulica)
7. Acabados (pintura, azulejos)
8. Mano de obra (20% del costo directo)

### ¿Qué salida genero?
- Tabla con desglose por partida
- Costo por m²
- Especificaciones mínimas según zona
- Presupuesto total

---

## Análisis de Datos

```
ENTRADA:
├─ Parámetros de proyecto
│  ├─ area_m2
│  ├─ num_pisos
│  ├─ zona_sismica (1-3)
│  └─ acabado_nivel (1-3)
│
└─ Precios unitarios (matriz)
   ├─ precio_concreto_m3
   ├─ precio_acero_kg
   ├─ precio_block_m2
   └─ ...

PROCESO:
├─ Calcular dimensiones estimadas
├─ Calcular cantidades por partida
├─ Calcular costos por partida
└─ Agregar gastos indirectos

SALIDA:
├─ Tabla de costos
├─ Resumen ejecutivo
└─ Recomendaciones
```

---

## Próxima Clase

Diseño detallado + primeras funciones implementadas.
