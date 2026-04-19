# src/core/ledger.py
class InvalidTransaction(Exception):
    pass

class Ledger:
    def __init__(self):
        # We track global circulating supply to ensure no leaks
        self.supply = {
            "gold": 0.0,
            "bread": 0,
            "wheat": 0
        }
    
    def mint(self, target_dict, item, amount):
        """Mints resources into existance (from the void). Should only be used by world generation."""
        if amount <= 0: return False
        if item not in target_dict:
            target_dict[item] = 0.0 if item == "gold" else 0
        
        target_dict[item] += amount
        self.supply[item] += amount
        return True
        
    def destroy(self, target_dict, item, amount):
        """Destroys resources back to the void (e.g. eating bread)."""
        if amount <= 0: return False
        if target_dict.get(item, 0) < amount:
            return False
            
        target_dict[item] -= amount
        self.supply[item] -= amount
        return True

    def transfer(self, source_dict, target_dict, item, amount, source_key=None, target_key=None):
        """Atomically moves resources from source to target. Supports sub-accounts via optional keys."""
        if amount <= 0: return False
        
        s_k = source_key if source_key else item
        t_k = target_key if target_key else item
        
        # ORO v11.4/v30.3.1: Nadie puede entrar en deuda.
        if source_dict.get(s_k, 0) < amount:
            return False
        
        if t_k not in target_dict:
            target_dict[t_k] = 0.0 if item == "gold" else 0
            
        source_dict[s_k] -= amount
        target_dict[t_k] += amount
        return True

ItemManager = Ledger()

class MarketPrice:
    def __init__(self, initial_p):
        self.P = initial_p
