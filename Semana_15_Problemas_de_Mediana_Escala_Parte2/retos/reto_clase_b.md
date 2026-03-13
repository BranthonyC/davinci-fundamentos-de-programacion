# Retos Clase B - Semana 15: Reportes y Validación

## Tarea 1: Validación
Implementa `validar_datos()` que verifique:
- Área > 0 y < 10000
- Pisos entre 1 y 20
- Acabado en {1, 2, 3}
- Zona sísmica válida

## Tarea 2: Reportes
Implementa `reporte_presupuesto()` que muestre:
- Especificaciones
- Desglose completo
- Resumen
- Validaciones

## Prueba Final
```python
if validar_datos(100, 2, 2):
    res = estimador_costo_casa(100, 2, 2)
    reporte_presupuesto(res, 100, 2, 2)
```
