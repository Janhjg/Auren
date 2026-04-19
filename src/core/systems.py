from src.core.ledger import ItemManager
import random

# --- SISTEMA BIOLÓGICO v30.3 (ORIGINAL) ---

def apply_biological_status(entities, accumulators, ticks_per_day, manager):
    """v30.3: Gestión de vitalidad y fatiga original."""
    for aid, a in entities.items():
        if a["state"] != "VIVO": continue
        
        # Stamina y fatiga
        a["stamina"] = max(0, a.get("stamina", 100) - 0.1)
        
        # Ciclo de sueño
        if a.get("stamina", 100) < 20: 
            a["is_sleeping"] = True
        if a.get("is_sleeping"):
            a["stamina"] = min(100, a["stamina"] + 2.5)
            if a["stamina"] >= 100: a["is_sleeping"] = False

def consume_resources(entities, accumulators, manager):
    """v30.3: Consumo proactivo de pan."""
    for aid, a in entities.items():
        if a["state"] != "VIVO": continue
        
        # Umbral proactivo de alimentación
        if a.get("hunger", 100) < 80:
            inv = a["inventory"]
            # Prioridad 1: Bolsillo
            if inv.get("bread", 0) >= 1:
                inv["bread"] -= 1
                a["hunger"] = min(100, a["hunger"] + 50)
                a["stamina"] = min(100, a.get("stamina", 100) + 10)
                manager.log_event(aid, "EAT", 1, "Bread (Pocket)")
                accumulators['pan']['demand'] += 1
            # Prioridad 2: Cuentas de Negocio
            elif a.get("perfil") in ["Panadero", "Almacenero"]:
                b_key = "pan_negocio" if a["perfil"] == "Panadero" else "pan_almacen"
                if inv.get(b_key, 0) > 0:
                    inv[b_key] -= 1
                    a["hunger"] = min(100, a["hunger"] + 50)
                    manager.log_event(aid, "EAT_BUSINESS", 1, f"From {b_key}")
                    accumulators['pan']['demand'] += 1

# --- SISTEMA DE PRODUCCIÓN v30.3 ---

def regenerate_wheat(entities, nodes, market_trigo, accumulators, tick):
    """v30.3: Producción de trigo campesino (Jornada de 8h)."""
    # Ventana laboral: 8 horas (400 ticks) tras el amanecer
    work_window = (138 <= (tick % 550) <= 538)
    
    for aid, a in entities.items():
        if a["state"] != "VIVO" or a["perfil"] != "Campesino": continue
        if a.get("is_sleeping") or not work_window: continue
        
        # v30.3+: Capacidad aumentada a 25 para optimizar la jornada corta
        if a.get("stamina", 100) > 20 and a["inventory"].get("wheat", 0) < 25:
            a["stamina"] -= 10
            a["inventory"]["wheat"] = a["inventory"].get("wheat", 0) + 1
            accumulators['trigo']['supply'] += 1

def apply_bakery_work(entities, nodes, market_trigo, market_pan, accumulators, tick, manager):
    """v30.3: Panadería Industrial."""
    for aid, a in entities.items():
        if a["state"] != "VIVO" or a["perfil"] != "Panadero": continue
        if a.get("is_sleeping"): continue
        
        inv = a["inventory"]
        if inv.get("trigo_negocio", 0) >= 1:
            inv["trigo_negocio"] -= 1
            inv["pan_negocio"] = inv.get("pan_negocio", 0) + 2
            manager.log_event(aid, "BAKE", 2, "Industrial Batch")

def build_spatial_grid(entities):
    pass

# --- COMERCIO TRIANGULAR v30.3 (ESTABLE) ---

def conduct_local_trade(entities, nodes, market_trigo, market_pan, accumulators, tick, manager):
    """v30.3: El corazón del flujo económico de Auren."""
    rey = entities[0]
    almacenero = next((a for a in entities.values() if a["perfil"] == "Almacenero"), None)
    
    for aid, a in entities.items():
        if a["state"] != "VIVO": continue
        inv = a["inventory"]
        
        # 1. CAMPESINO VENDE TRIGO (-> Almacenero)
        if a["perfil"] == "Campesino" and inv.get("wheat", 0) > 0:
            if almacenero:
                qty = inv["wheat"]
                price = qty * market_trigo.P
                # El Almacenero usa oro_negocio para comprar materia prima (Límite v30.3+: 50u)
                if almacenero["inventory"].get("oro_negocio", 0) >= price and almacenero["inventory"].get("trigo_almacen", 0) < 50:
                    if ItemManager.transfer(inv, almacenero["inventory"], "wheat", qty, target_key="trigo_almacen"):
                        ItemManager.transfer(almacenero["inventory"], inv, "gold", price, source_key="oro_negocio", target_key="gold")
                        manager.log_event(aid, "SELL_WHEAT", price, "To Storekeeper")
                        accumulators['trigo']['demand'] += qty

        # 2. ALMACENERO VENDE TRIGO (-> Panadero)
        if a["perfil"] == "Panadero" and almacenero:
            needed = 6 - inv.get("trigo_negocio", 0)
            if needed > 0:
                stock = almacenero["inventory"].get("trigo_almacen", 0)
                to_buy = min(needed, stock)
                cost = to_buy * market_trigo.P
                if to_buy > 0 and inv.get("oro_negocio", 0) >= cost:
                    if ItemManager.transfer(almacenero["inventory"], inv, "wheat", to_buy, source_key="trigo_almacen", target_key="trigo_negocio"):
                        # El Almacenero recibe el oro en su cuenta de negocio
                        ItemManager.transfer(inv, almacenero["inventory"], "gold", cost, source_key="oro_negocio", target_key="oro_negocio")
                        manager.log_event(aid, "BUY_WHEAT", cost, "Industrial Resource")

        # 3. PANADERO VENDE PAN (-> Almacenero)
        if a["perfil"] == "Panadero" and inv.get("pan_negocio", 0) > 0:
            if almacenero:
                qty = inv["pan_negocio"]
                price = qty * market_pan.P * 0.9 # Precio mayorista
                if almacenero["inventory"].get("oro_negocio", 0) >= price:
                    if ItemManager.transfer(inv, almacenero["inventory"], "bread", qty, source_key="pan_negocio", target_key="pan_almacen"):
                        ItemManager.transfer(almacenero["inventory"], inv, "gold", price, source_key="oro_negocio", target_key="oro_negocio")
                        manager.log_event(aid, "SELL_BREAD_IND", price, "To Hub")
                        accumulators['pan']['supply'] += qty

        # 4. ALMACENERO VENDE PAN AL PUEBLO
        if inv.get("bread", 0) < 5 and a.get("hunger", 100) < 95:
            # Proveedores: Almacenero > Rey (Reserva)
            vendedores = [v for v in entities.values() if v["perfil"] in ["Almacenero", "Rey"]]
            prov = [v for v in vendedores if v["id"] != 0 and v["inventory"].get("pan_almacen", 0) > 0]
            
            if prov:
                vend = prov[0]
                s_key = "pan_almacen"
                tax = 0.15
                base = market_pan.P
            else:
                vend = rey
                s_key = "bread"
                if vend["inventory"].get(s_key, 0) < 5: ItemManager.mint(vend["inventory"], "bread", 50)
                tax = 0.0
                base = market_pan.P * 1.5
            
            total = base * (1 + tax)
            g_key = "gold"
            if a["perfil"] == "Panadero" and inv.get("gold", 0) < total: g_key = "oro_negocio"
            
            if inv.get(g_key, 0) >= total:
                # El vendedor recibe el oro en oro_negocio si es Almacenero
                target_k = "oro_negocio" if vend["perfil"] == "Almacenero" else "gold"
                if ItemManager.transfer(vend["inventory"], inv, "bread", 1, source_key=s_key, target_key="bread"):
                    ItemManager.transfer(inv, vend["inventory"], "gold", total, source_key=g_key, target_key=target_k)
                    manager.log_event(aid, "BUY_BREAD", total, f"From {vend['perfil']}")

# --- ECONOMÍA v30.3 ---

def apply_economic_maintenance(entities, nodes, tick, manager):
    """v30.3: Jerarquía fiscal y salarios."""
    rey = entities[0]
    oro_rey = rey["inventory"].get("gold", 0)
    
    # --- SOBERANÍA MONETARIA v30.3 ---
    if oro_rey < 500:
        ItemManager.mint(rey["inventory"], "gold", 3000)
        manager.log_event(0, "SOVEREIGN_CREDIT", 3000.0, "Emergency Liquidity")
    
    tasa = 0.2 # Tasa base
    if oro_rey < 2000: tasa = 0.5
    elif oro_rey > 4000: tasa = 0.1
    
    is_payday = (tick > 0 and tick % 550 == 0)
    
    for aid, a in entities.items():
        if a["state"] != "VIVO": continue
        inv = a["inventory"]
        
        # Pagos Realizados por el Rey
        if a["perfil"] == "Noble" and is_payday:
            ItemManager.transfer(rey["inventory"], inv, "gold", 15.0)
            manager.log_event(aid, "SALARY", 15.0, "Noble Stipend")
            
        elif a["perfil"] == "Almacenero" and is_payday:
            ItemManager.transfer(rey["inventory"], inv, "gold", 25.0)
            manager.log_event(aid, "SALARY", 25.0, "Storekeeper Stipend")
        
        # --- RED DE SEGURIDAD v30.3 (GRACIA REAL) ---
        elif inv.get("gold", 0) < 2.0 and a["hunger"] < 50:
            if rey["inventory"]["gold"] > 100:
                ItemManager.transfer(rey["inventory"], inv, "gold", 5.0)
                manager.log_event(aid, "GRACE_STIPEND", 5.0, "Royal Charity")

        # Recaudación Fiscal (v30.3: Justicia Universal)
        if a["perfil"] == "Noble":
            gold = inv.get("gold", 0)
            if gold > 20:
                ItemManager.transfer(inv, rey["inventory"], "gold", (gold - 20) * tasa)
        
        elif a["perfil"] in ["Panadero", "Almacenero"]:
            # Los negocios también contribuyen a la soberanía
            biz_gold = inv.get("oro_negocio", 0)
            if biz_gold > 50:
                ItemManager.transfer(inv, rey["inventory"], "gold", (biz_gold - 50) * tasa, source_key="oro_negocio", target_key="gold")

def calculate_stability_index(entities, nodes):
    vivos = [a for a in entities.values() if a["state"] == "VIVO"]
    if not vivos: return 0.0
    h_avg = sum(a["hunger"] for a in vivos) / len(vivos)
    return max(0, min(1, h_avg / 100.0))

def finalize_tick(manager, accumulators):
    pass
