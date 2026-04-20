import uuid
import time

class Resource:
    """Base class for all physical items in Auren."""
    def __init__(self, resource_type: str, creator_id: str):
        self.id = str(uuid.uuid4())[:8]
        self.type = resource_type
        self.creator_id = creator_id
        self.created_tick = 0 # To be set by engine if needed
        self.quality = 1.0

    def __repr__(self):
        return f"<{self.type.upper()} id={self.id}>"

class Wheat(Resource):
    """Raw material harvested by Farmers."""
    def __init__(self, creator_id: str):
        super().__init__("trigo", creator_id)

class Bread(Resource):
    """Consumption item baked by Bakers."""
    def __init__(self, creator_id: str):
        super().__init__("pan", creator_id)
        self.satiety_value = 110.0 # Full recovery + buffer for missing 1 day
