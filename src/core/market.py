import math

class Market:
    """
    Motor de Equilibrio de Mercado (Walras) - Proyecto Auren v2.0.
    Gestiona la evolución de precios basada en la discrepancia entre oferta y demanda.
    """
    
    def __init__(self, name, P_ref, eps_d, eps_s, alpha=0.10):
        self.name = name
        self.P = P_ref            # Precio actual (flotante)
        self.P_ref = P_ref        # Precio de referencia histórico
        self.eps_d = eps_d        # Elasticidad Demanda (ε_d > 0)
        self.eps_s = eps_s        # Elasticidad Oferta (ε_s > 0)
        self.alpha = alpha        # Velocidad de ajuste del mercado

    def get_price(self):
        """Retorna el precio actual del bien."""
        return self.P

    def demand_curve(self, Qd_ref, P=None):
        """
        Qd(P) = Qd_ref * (P_ref / P)^eps_d
        Retorna la cantidad demandada estimada para un precio dado.
        """
        current_p = P or self.P
        if current_p <= 0: return Qd_ref * 10 # Cap de seguridad
        return Qd_ref * math.pow(self.P_ref / current_p, self.eps_d)

    def supply_curve(self, Qs_ref, P=None):
        """
        Qs(P) = Qs_ref * (P / P_ref)^eps_s
        Retorna la cantidad ofertada estimada para un precio dado.
        """
        current_p = P or self.P
        return Qs_ref * math.pow(current_p / self.P_ref, self.eps_s)

    def calculate_equilibrium(self, Qd_ref, Qs_ref):
        """
        P* = P_ref * (Qd_ref / Qs_ref)^(1 / (ε_d + ε_s))
        Calcula el precio de equilibrio analítico teórico.
        """
        if Qs_ref <= 0: return self.P * 1.5 # Presión alcista si no hay oferta
        ratio = Qd_ref / Qs_ref
        exp = 1.0 / (self.eps_d + self.eps_s)
        return self.P_ref * math.pow(ratio, exp)

    def adjust_macro_price(self, total_gold, total_stock, k_factor=1.0):
        """
        Teoría Cuantitativa del Dinero (v14.4): P = (M * V) / Q
        Ajusta el precio basándose en la masa monetaria total y el stock real del mundo.
        """
        if total_stock <= 0:
            self.P *= 1.10 # Presión alcista suave si no hay stock
        else:
            # El precio es proporcional a la densidad de oro por unidad de bien
            target_p = (total_gold / total_stock) * k_factor
            
            # Suavizado para evitar oscilaciones violentas (alpha de la clase)
            self.P = (self.P * (1 - self.alpha)) + (target_p * self.alpha)
            
        # Suelo de seguridad para evitar precios gratis que rompan la división
        self.P = max(0.01, self.P)
        return self.P

    def __repr__(self):
        return f"Market({self.name}, P={self.P:.3f})"

