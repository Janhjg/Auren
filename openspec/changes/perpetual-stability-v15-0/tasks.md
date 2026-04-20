# Tareas: Autonomía Económica 25K (Sin Parches)

## 1. Ajuste de Condiciones Iniciales (Límite 25,000 M)
- [x] 1.1 Restaurar distribuciones base en `Game/main.py`: Rey(11000), Nobles(3000), Almacen(1000), Panaderos(2000), Campesinos(284*19). (Total: 22,396 M).
- [x] 1.2 Asegurar que el Día 1 cada quien reciba exactamente 3 panes (`for _ in range(3)`).
- [x] 1.3 Asignar todo el oro de Reyes y Nobles a su `wealth` y 0 a su `investment_wealth`.

## 2. Ajuste de Velocidad de Producción
- [x] 2.1 En `Game/systems/production.py`, ajustar horneado a 35 diarios exactos (rate = 17.5 / 300.0).

## 3. Cierre del Socavón Fiscal Walrasiano
- [x] 3.1 En `Game/data/constants.py`, corregir `KING_WAGE_FARMER` a 20.0 M/día (según metodología).
- [x] 3.2 En `Game/systems/economy.py`, redireccionar préstamos y salarios pagados por el Rey para que descuenten desde `rei.wealth`.
- [x] 3.3 Redireccionar tributos de nobles para que entren a `rei.wealth` (y provengan de `n.wealth` de los nobles) en vez del investment.
- [x] 3.4 Eliminar la inyección de estipendios (apartado 4).

## 4. Verificación
- [x] 4.1 Correr test de 100 días y comprobar 25/25 vivos y masa monetaria inalterada en ~22,396 M.
