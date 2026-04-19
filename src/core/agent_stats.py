import math

class StatManager:
    """
    Tier 1A: Gestor de Estadísticas de 5 Capas (v7.0 Maestro).
    Implementa el Tratado Estadístico Maestro: HP, Hambre, Sed, Estamina, Fatiga.
    """
    
    @staticmethod
    def apply_vital_decay(agent, tick_count):
        """Tier 1: Vitales. Actualización por cada tick (v20.0: Escala Densa)."""
        inv = agent["inventory"]
        last_action = agent.get("last_action", "IDLE")
        
        # v20.2: DETERMINACIÓN DE FASE DINÁMICA (Service Shifts)
        day_tick = tick_count % 550
        
        # Umbrales diferenciados: Servicio (Panadero/Almacenero) vs Estándar
        if agent["perfil"] in ["Panadero", "Almacenero"]:
            is_sleeping_hours = (day_tick < 80) # Se despiertan al tick 80
        else:
            is_sleeping_hours = (day_tick < 138) # Horario estándar

        
        # 1.1 HAMBRE (H) - dH/dt ~ 45 u/día (v20.7: 0.085/tick - Metabolismo Equilibrado)
        hunger_decay = 0.085


        agent["hunger"] = max(0, agent.get("hunger", 100.0) - hunger_decay)
        
        # 1.2 SED (S) - dS/dt ~ 36 unidades/día (v20.0: 0.065/tick)
        base_thirst_decay = 0.065
        if last_action == "MOVE" and agent.get("distance_travelled", 0) > 30:
            base_thirst_decay = 0.095
        agent["thirst"] = max(0, agent.get("thirst", 100.0) - base_thirst_decay)
        
        # 1.3 FATIGA (F) Y 1.4 ESTAMINA (E)
        is_home = (agent["position"] == agent["home_node"])
        # v20.0: El sueño es sagrado si estamos en horas de sueño
        is_actually_sleeping = is_home and is_sleeping_hours
        
        if is_actually_sleeping:
            # Recuperación: 100% en 138 ticks -> 0.73/tick
            fatigue_delta = -0.73
            stamina_delta = 0.73
        else:
            # Gasto moderado durante el día (v20.0: 0.022/tick)
            fatigue_delta = 0.022
            if last_action in ["WORK", "MOVE"]:
                stamina_delta = -0.025
            else:
                stamina_delta = 0.005 # Recuperación ligera en reposo
            
        agent["fatigue"] = max(0, min(100.0, agent.get("fatigue", 0.0) + fatigue_delta))
        agent["stamina"] = max(0, min(100.0, agent.get("stamina", 100.0) + stamina_delta))

        
        # 1.5 SALUD (HP)
        hp_loss = 0
        if agent["hunger"] <= 0:
            agent["t_ayuno"] = agent.get("t_ayuno", 0) + 1
            hp_loss += 0.833 if agent["t_ayuno"] > 10 else 0.25
        else:
            agent["t_ayuno"] = 0
            
        if agent["thirst"] <= 0:
            hp_loss += 0.5
            
        # Recuperación de HP
        if is_actually_sleeping and agent["hunger"] > 20:
            hp_loss -= 0.5 if agent["hunger"] > 50 else 0.2
            
        agent["hp"] = max(0, min(100.0, agent.get("hp", 100.0) - hp_loss))

        
        if agent["hp"] <= 0:
            agent["state"] = "MUERTO"

    @staticmethod
    def calculate_efficiency(agent):
        """Tier 2: Multiplicador de Eficiencia (Maestro)."""
        # HP
        hp = agent.get("hp", 100.0)
        f_hp = hp / 100.0
        
        # Hambre
        h = agent.get("hunger", 100.0)
        if h > 50: f_h = 1.0
        elif h > 30: f_h = 0.85
        else: f_h = 0.60
        
        # Sed
        s = agent.get("thirst", 100.0)
        if s > 40: f_s = 1.0
        elif s > 20: f_s = 0.85
        else: f_s = 0.50
        
        # Estamina
        f_e = agent.get("stamina", 100.0) / 100.0
        
        # Fatiga
        f = agent.get("fatigue", 0.0)
        if f < 40: f_f = 1.0
        elif f < 90: f_f = 0.70
        else: f_f = 0.30
        
        # Moral
        m = agent.get("moral", 70.0)
        f_m = 0.50 + 0.50 * (m / 100.0)
        
        # Habilidad (Tier 4)
        sk = agent.get("skill_level", 1)
        f_sk = 1.0 + 0.12 * (sk - 1)
        return f_hp * f_h * f_s * f_e * f_f * f_m * f_sk

    @staticmethod
    def calculate_speed(agent):
        """Tier 1A: Motor Cinemático v13.3. Calcula la velocidad real (u/tick)."""
        base_speed = 1.0
        
        # Penalizadores
        if agent.get("fatigue", 0) > 80: base_speed *= 0.6
        if agent.get("hunger", 100) < 30: base_speed *= 0.5
        if agent.get("thirst", 100) < 30: base_speed *= 0.5
        if agent.get("hp", 100) < 50: base_speed *= 0.7
        
        # Bonos
        if agent.get("moral", 70) > 80 and agent.get("hp", 100) > 90:
            base_speed *= 1.2
            
        return max(0.2, base_speed) # Mínimo 0.2 para que no se congelen
