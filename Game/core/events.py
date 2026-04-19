from collections import defaultdict
from typing import Callable, Any

class EventBus:
    """
    Lightweight Message Bus for decoupled system communication.
    Ensures zero circular dependencies between core systems.
    """
    def __init__(self):
        self._subscribers = defaultdict(list)

    def subscribe(self, event_type: str, callback: Callable[[Any], None]):
        """Subscribe a callback function to an event type."""
        self._subscribers[event_type].append(callback)

    def emit(self, event_type: str, data: Any = None):
        """Emit an event with optional data to all subscribers."""
        for callback in self._subscribers[event_type]:
            callback(data)

# Global singleton for the current simulation run
bus = EventBus()
