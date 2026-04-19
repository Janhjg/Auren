# Diseño Técnico: Rigor Económico v6.0

## Gestión de Liquidez (No-Inflation)

### Corrección en `issue_loan`
Se modificará la llamada en `EconomySystem.update()` para que identifique al agente `REY` antes de emitir cualquier crédito industrial.
```python
# Cierre de la fuga de oro
rei = next((a for a in agents if a.guild == "REY"), None)
if rei and p.investment_wealth < 500.0:
    self.issue_loan(1000.0, p, rei) # Deducción obligatoria del tesoro
```

## Protocolo de Reparto Equitativo (Lonja v6.0)

### Algoritmo Round-Robin
En lugar de agotar el stock del campesino con un solo panadero, se implementará un ciclo de rotación:
1. Identificar panaderos presentes.
2. Por cada lote de venta (10 unidades), rotar al siguiente panadero en la lista.
3. Repetir hasta agotar stock o liquidez de los compradores.

## Verificación de Masa Monetaria
Se actualizará el sistema de auditoría para realizar un `integrity_check`:
`SUM(agentes.wealth + agentes.investment_wealth) == gold_total_inicial`.
Se permite una tolerancia de +/- 0.01 por errores de redondeo de flotantes.
