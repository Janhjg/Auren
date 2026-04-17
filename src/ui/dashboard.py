from rich.live import Live
from rich.table import Table
from rich.panel import Panel
from rich.layout import Layout
from rich import box

class SimulationDashboard:
    def __init__(self, manager):
        self.manager = manager
        self.live = None

    def live_context(self):
        self.live = Live(self.generate_layout(), refresh_per_second=4, screen=True)
        return self.live

    def generate_layout(self):
        layout = Layout()
        layout.split_column(
            Layout(name="header", size=3),
            Layout(name="main"),
            Layout(name="footer", size=3)
        )
        
        layout["main"].split_row(
            Layout(name="agents_table", ratio=2),
            Layout(name="world_info", ratio=1)
        )

        layout["header"].update(Panel(f"[bold gold1]AUREN: PROTOTIPO SPRINT 0 - 'THE TRIGGER'[/bold gold1] | Tick: {self.manager.tick_count}", box=box.DOUBLE))
        layout["footer"].update(Panel(f"Arquitecto Superior al mando | Agentes Activos: {len([a for a in self.manager.entities.values() if a['state'] == 'VIVO'])}/29"))
        
        layout["agents_table"].update(self.create_agents_table())
        layout["world_info"].update(self.create_world_info())
        
        return layout

    def create_agents_table(self):
        table = Table(title="Estado de los Agentes", box=box.ROUNDED, expand=True)
        table.add_column("ID", justify="center")
        table.add_column("Nombre", justify="left")
        table.add_column("Hambre", justify="right")
        table.add_column("Pan", justify="center")
        table.add_column("Ubicación", justify="left")
        table.add_column("Motivación", justify="left")
        table.add_column("Estado", justify="center")

        for _, agent in self.manager.entities.items():
            hsum = agent["hunger"]
            color = "green" if hsum > 60 else "yellow" if hsum > 25 else "red"
            
            table.add_row(
                str(agent["id"]),
                agent["name"],
                f"[{color}]{hsum:>.1f}%[/{color}]",
                str(agent["inventory"]["bread"]),
                self.manager.nodes[agent["position"]]["name"],
                self.get_motivation_text(agent),
                f"[bold green]VIVO[/]" if agent["state"] == "VIVO" else "[bold red]MUERTO[/]"
            )
        return table

    def get_motivation_text(self, agent):
        """Tier 1A: Interpreta la acción para el usuario."""
        action = agent.get("last_action", "IDLE")
        hunger = agent.get("hunger", 100)
        
        if agent["state"] == "MUERTO": return "Fallecido"
        
        if hunger < 20: return "[bold red]¡PÁNICO: BUSCA COMIDA![/]"
        if action == "FORAGE": return "[bold cyan]Recolectando[/]"
        if action == "MOVE": 
            dist = self.manager.nodes[agent["position"]].get("dist_to_capital", "?")
            return f"Buscando Capital (Dist: {dist})"
        if hunger > 80: return "[dim]Reposo de Saciedad[/]"
        return "Vigilancia"

    def create_world_info(self):
        world_text = "[bold cyan]Información del Reino[/bold cyan]\n"
        world_text += f"Nodos Generados: {len(self.manager.nodes)}\n"
        world_text += "---\n"
        # Mostrar los 3 nodos con más hambre acumulada o recursos
        for i in range(len(self.manager.nodes)):
            node = self.manager.nodes[i]
            world_text += f"• {node['name']}: {node['resources']['bread']} Pan\n"
        
        return Panel(world_text, title="Geografía")

    def update(self):
        if self.live:
            self.live.update(self.generate_layout())
