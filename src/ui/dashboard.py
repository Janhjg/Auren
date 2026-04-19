from rich.live import Live
from rich.table import Table
from rich.panel import Panel
from rich.layout import Layout
from rich.console import Console
from rich import box
import os

class SimulationDashboard:
    def __init__(self, manager):
        self.manager = manager
        self.console = Console()
        self.live = None

    def generate_layout(self):
        layout = Layout()
        layout.split_column(
            Layout(name="header", size=4),
            Layout(name="main"),
            Layout(name="footer", size=3)
        )
        
        layout["main"].split_row(
            Layout(name="col_rural", ratio=1),
            Layout(name="col_stats", ratio=1),
            Layout(name="col_urban", ratio=1)
        )

        
        # --- HEADER: MACRO (IPR, T. Oro) ---
        day_tick = self.manager.tick_count % 550
        day = (self.manager.tick_count // 550) + 1
        
        # Determinar Fase Visual v20.2
        phase = "SUEÑO"
        if day_tick < 188: phase = "COMERCIO"
        elif day_tick < 489: phase = "TRABAJO"
        else: phase = "RESTO"
        
        ipr = getattr(self.manager, "current_ipr", 1.0)
        rey = next((a for a in self.manager.entities.values() if a["perfil"] == "Rey"), None)
        treasury = rey["inventory"].get("gold", 0) if rey else 0
        total_gold = sum(a["inventory"].get("gold", 0) for a in self.manager.entities.values())
        pop_viva = len([a for a in self.manager.entities.values() if a["state"] == "VIVO"])
        stability = getattr(self.manager, "stability_index", 0.0)
        
        header_text = f"[bold white]AUREN v30.3: TRUE GOLDEN[/] | [bold cyan]Día {day} ({day_tick}/550) [{phase}][/] | [bold green]Pob: {pop_viva}/{self.manager.num_agents}[/]\n"
        header_text += f"[bold magenta]IPR: {ipr:.3f}[/] | [bold yellow]Tesoro Real: {treasury:.1f}[/] | [bold blue]Estabilidad: {stability:.2f}[/] | [bold white]$P: {self.manager.market_pan.P:.3f}[/]"
        layout["header"].update(Panel(header_text, style="blue"))

        
        # --- COLUMNA IZQUIERDA: RURAL (Campesinos y Nobles) ---
        rural_agents = [a for a in self.manager.entities.values() if a["perfil"] in ["Campesino", "Noble"]]
        layout["col_rural"].update(self.create_agent_table(rural_agents, "Feudos (Rural)"))
        
        # --- COLUMNA CENTRAL: TELEMETRÍA ECONÓMICA ---
        stats_text = self.create_stats_panel()
        layout["col_stats"].update(Panel(stats_text, title="Centro de Comando Económico", border_style="cyan"))
        
        # --- COLUMNA DERECHA: URBANA (Panaderos, Almacenero, Rey) ---
        urban_agents = [a for a in self.manager.entities.values() if a["perfil"] in ["Panadero", "Almacenero", "Rey"]]
        layout["col_urban"].update(self.create_agent_table(urban_agents, "Corte y Oficios (Urbano)"))
        
        # --- FOOTER: NODOS ---
        world_info = ""
        for i in [0, 1, 2, 3, 4, 5]:
            node = self.manager.nodes.get(i)
            if node:
                res = node["resources"]
                world_info += f"| {node['name'][:5]}: [white]P{res.get('bread',0):.0f}[/] [dim]W{res.get('wheat',0):.0f}[/] "
        
        layout["footer"].update(Panel(f"Tick: {self.manager.tick_count} {world_info}|", border_style="dim"))
        
        return layout

    def create_stats_panel(self):
        """Genera el contenido del centro de comando."""
        s = self.manager.stats
        p_t = self.manager.market_trigo.P
        p_p = self.manager.market_pan.P
        
        # Tendencias
        def get_trend(hist):
            if len(hist) < 2: return "·"
            return "[bold green]↓[/]" if hist[-1] < hist[-2] else "[bold red]↑[/]"
        
        t_trigo = get_trend(s["p_trigo_hist"])
        t_pan = get_trend(s["p_pan_hist"])
        
        # Auditoría de Stock
        stock_pan = sum(a["inventory"].get("bread", 0) for a in self.manager.entities.values())
        stock_pan += sum(node["resources"].get("bread", 0) for node in self.manager.nodes.values())
        
        # Tendencia de Stock v12.3
        t_stock = get_trend(s["stock_pan_hist"])
        
        # STOCK GLOBAL (v20.4)
        total_p = sum(a["inventory"].get("bread", 0) for a in self.manager.entities.values())
        total_p += sum(n["resources"].get("bread", 0) for n in self.manager.nodes.values())
        
        total_w = sum(a["inventory"].get("wheat", 0) for a in self.manager.entities.values())
        total_w += sum(n["resources"].get("wheat", 0) for n in self.manager.nodes.values())

        # PROMEDIOS BIOLÓGICOS (v20.4)
        vivos = [a for a in self.manager.entities.values() if a["state"] == "VIVO"]
        avg_h = sum(a["hunger"] for a in vivos) / len(vivos) if vivos else 0
        avg_s = sum(a["stamina"] for a in vivos) / len(vivos) if vivos else 0
        avg_hp = sum(a["hp"] for a in vivos) / len(vivos) if vivos else 0

        stats = f"[bold white]SALUD NACIONAL[/]\n"
        stats += f"  Vitalidad (HP): [{ 'green' if avg_hp > 80 else 'red' }]{avg_hp:.1f}%[/]\n"
        stats += f"  Nutrición (H): [{ 'green' if avg_h > 50 else 'yellow' }]{avg_h:.1f}%[/]\n"
        stats += f"  Energía (E):   [{ 'green' if avg_s > 40 else 'blue' }]{avg_s:.1f}%[/]\n\n"

        stats += f"[bold white]ACTIVOS TOTALES (Suministro)[/]\n"
        stats += f"  Stock Pan:   [bold cyan]{total_p:.0f}[/] {get_trend(s['stock_pan_hist'])}\n"
        stats += f"  Stock Trigo: [bold yellow]{total_w:.0f}[/] (Grano)\n\n"

        stats += f"[bold white]FLUJO DE PAN (u/t)[/]\n"
        stats += f"  Producción: [green]{s['vel_produccion']:.3f}[/]\n"
        stats += f"  Consumo:    [red]{s['vel_consumo']:.3f}[/]\n"
        stats += f"  Balance:    [{'green' if s['vel_produccion'] >= s['vel_consumo'] else 'red'}]{s['vel_produccion'] - s['vel_consumo']:.3f}[/]\n\n"

        
        stats += f"[bold white]ESTADÍSTICAS REINO[/]\n"
        stats += f"  Pan (V):     [cyan]{p_p:.3f}[/] {get_trend(s['p_pan_hist'])}\n"
        stats += f"  Trigo (V):   [yellow]{p_t:.3f}[/] {get_trend(s['p_trigo_hist'])}\n"
        stats += f"  IPR Global:  [magenta]{getattr(self.manager, 'current_ipr', 1.0):.3f}[/]\n"
        stats += f"  Actividad:   [dim]{s.get('distancia_recorrida_hoy', 0):.0f} px[/]\n"
        
        return stats



    def create_agent_table(self, agent_list, title):
        table = Table(box=box.SIMPLE, expand=True, show_header=True)
        table.add_column("ID", style="dim", width=2)
        table.add_column("Perfil", style="bold", width=10)
        table.add_column("Bio (HP/H/E)", width=15)
        table.add_column("Oro/Pan", width=12)

        for agent in agent_list:
            if agent["state"] == "MUERTO":
                table.add_row(f"{agent['id']}", agent["perfil"][:8], "[red]MUERTO[/]", "-", "-")
                continue

            bio = f"[green]{agent['hp']:.0f}[/]/[yellow]{agent['hunger']:.0f}[/]/[magenta]{agent['stamina']:.0f}[/]"
            
            # v30.11: Visibilidad de Inventarios de Negocio
            inv_p = f"[yellow]{agent['inventory']['gold']:.1f}[/]/[white]{agent['inventory']['bread']:.0f}[/]"
            
            if agent["perfil"] == "Panadero":
                inv_biz = f" [dim]| Neg: [yellow]{agent['inventory'].get('oro_negocio',0):.1f}[/] [white]P{agent['inventory'].get('pan_negocio',0):.0f}[/] [yellow]W{agent['inventory'].get('trigo_negocio',0):.0f}[/][/]"
                inv = inv_p + inv_biz
            elif agent["perfil"] == "Almacenero":
                inv_biz = f" [dim]| Neg: [yellow]{agent['inventory'].get('oro_negocio',0):.1f}[/] [white]P{agent['inventory'].get('pan_almacen',0):.0f}[/] [yellow]W{agent['inventory'].get('trigo_almacen',0):.0f}[/][/]"
                inv = inv_p + inv_biz
            else:
                inv = inv_p
            
            table.add_row(f"{agent['id']}", agent["perfil"][:8], bio, inv)
        
        return Panel(table, title=title)

    def live_context(self):
        self.live = Live(self.generate_layout(), refresh_per_second=4, screen=False)
        return self.live

    def update(self):
        if self.live:
            self.live.update(self.generate_layout())
