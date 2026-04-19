# Propuesta: Sistema de Gestión de Agua v5.2

## Problema
El sistema actual de hidratación es de "reseteo instantáneo" y no requiere gestión logística por parte de los agentes. Esto reduce el realismo sistémico y elimina la necesidad de planificación diaria.

## Solución
Implementar un sistema de stock discreto (litros) donde cada agente gestiona su propio depósito de agua.

## Requerimientos Técnicos
1. **Stock del Agente**:
   - Capacidad Máxima: 8.0 Litros.
   - Umbral de Recarga: < 3.0 Litros.
2. **Consumo y Metabolismo**:
   - Drenaje diario: 80% de la barra de sed (0.14545 por tick).
   - Hidratación por Litro: +40% de sed.
   - Consumo diario objetivo: 2 Litros.
3. **Logística**:
   - Los agentes deben ir a la fuente física para rellenar su stock completo (8L).
   - El agua en la fuente sigue siendo gratuita.

## Impacto
Los agentes ahora visitarán la fuente cada 3-4 días aproximadamente, añadiendo una nueva variable a su rutina diaria y asegurando la supervivencia a largo plazo mediante la gestión proactiva de recursos.
