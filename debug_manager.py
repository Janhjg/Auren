import sys
import os
import time

# Añadir la raíz del proyecto al path
sys.path.append(os.getcwd())

from src.core.engine import SimulationManager
from rich.console import Console
from rich.table import Table

def run_debug():
    console = Console()
    console.print("[bold green]INICIANDO DEPURA-ENGINE MAESTRO v7.2[/]")
    
    manager = SimulationManager(num_agents=10, headless=False)
    # No es necesario llamar a initialize_agents, ya lo hace el __init__
    
    try:
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            manager.run_tick()
            
            # Tabla Simplificada
            table = Table(title=f"AUREN TICK: {manager.tick_count} | IS: {getattr(manager, 'stability_index', 0)}")
            table.add_column("ID")
            table.add_column("Pos")
            table.add_column("HP/H/S")
            table.add_column("Acción")
            
            for i in range(len(manager.entities)):
                a = manager.entities[i]
                if a["state"] == "VIVO":
                    table.add_row(
                        str(i), 
                        str(a["position"]), 
                        f"{a['hp']:.0f}/{a['hunger']:.0f}/{a['thirst']:.0f}",
                        a["last_action"]
                    )
                else:
                    table.add_row(str(i), "-", "[red]MUERTO[/]", "-")
            
            console.print(table)
            time.sleep(1.0)
            
    except KeyboardInterrupt:
        console.print("\n[bold yellow]DEPURACIÓN FINALIZADA POR EL ARQUITECTO.[/]")

if __name__ == "__main__":
    run_debug()
