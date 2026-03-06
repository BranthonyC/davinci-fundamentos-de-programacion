# Problemas de Mediana Escala - Parte 2B

## Slide 1: Refinamiento del Código
- Después de implementación: revisar y mejorar
- Eliminar duplicación
- Mejorar nombres
- Optimizar lógica

## Slide 2: Revisión de Código
Checklist después de implementar:
- [ ] ¿Tiene nombres descriptivos?
- [ ] ¿Cada función hace una cosa?
- [ ] ¿Hay código repetido?
- [ ] ¿Se valida todo?
- [ ] ¿Se manejan errores?

## Slide 3: Optimizaciones Simples
```python
# ❌ Lento: Busca lineal múltiple
for est in estudiantes:
    if est['id'] == 5:
        print(est)

# ✓ Mejor: Búsqueda rápida
def buscar(lista, id):
    for est in lista:
        if est['id'] == id:
            return est
    return None
```

## Slide 4: Refactorización
Reorganizar código sin cambiar funcionalidad:
- Extraer funciones comunes
- Eliminar variables innecesarias
- Mejorar flujo

## Slide 5: Mantenibilidad
Código mantenible es código que:
- Es fácil de entender
- Se puede modificar sin quebrar todo
- Tiene comentarios donde es necesario
- Tiene buena estructura

## Slide 6: Escalabilidad
Prepararse para crecimiento:
- ¿Qué pasa si hay 1000 estudiantes?
- ¿Qué pasa si hay 10 operadores?
- ¿Qué pasa si necesito persistencia?

## Slide 7: Testing y QA
- Pruebas unitarias: Probar funciones
- Pruebas de integración: Probar juntas
- Pruebas de usuario: ¿Es fácil de usar?

## Slide 8: Lecciones Aprendidas
- ¿Qué funcionó bien?
- ¿Qué fue difícil?
- ¿Cómo mejorar?
- Documentar para próximos proyectos
