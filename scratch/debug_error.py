import sys
import os
import traceback

# Root is one level up from scratch
root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if root not in sys.path:
    sys.path.insert(0, root)

try:
    from src.core.engine import SimulationManager
    from src.ui.dashboard import SimulationDashboard
    
    manager = SimulationManager(num_agents=25)
    for i in range(5):
        manager.run_tick()
    
    db = SimulationDashboard(manager)
    layout = db.generate_layout()
    print("Dashboard generation success!")
except:
    traceback.print_exc()
