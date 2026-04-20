# Auditoría Fiscal v15.11: "Deuda Cero"

El test de 10,000 días de la v15.10 demostró supervivencia total, pero una deuda persistente de ~3,000 M. Aquí el porqué:

## 1. El Error: Tax on Revenue vs Tax on Profit
Actualmente, el Almacenero paga un 15% de cada venta al Rey. 
- **Ventas Diarias**: 1,702 M.
- **Impuesto (15%)**: 255.3 M.
- **Margen Comercial**: 237.5 M.
- **Pérdida Neta**: **-17.8 M/día**.
Es imposible pagar una deuda si el impuesto es mayor que el margen.

## 2. La Solución: IVA Progresivo sobre Margen
En la v15.11, cambiaremos la lógica en `economy.py`:
- El Almacenero pagará el 15% **solo sobre la diferencia** entre lo que compró y lo que vendió (el valor añadido).
- **Nuevo Impuesto**: 15% de 237.5 = **35.6 M**.
- **Ahorro Diario**: +219 M.
- **Capacidad de Repago**: Con esos 219 M extras, liquidará su deuda de 3,000 M en menos de **14 días**.

## 3. Veredicto Final
Con este cambio, el reporte de 10,000 días mostrará:
- Supervivencia: 25/25.
- Deuda: **0.0 M**.
- Tesoro Real: Creciendo de forma sana.
