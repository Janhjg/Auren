import time
import os
import sys
import traceback
from rich.live import Live
from rich.table import Table
from rich.layout import Layout
from rich.panel import Panel
from rich.console import Console
from rich import box
from Game.main import bootstrap_simulation
from Game.systems.economy import EconomySystem

console = Console()

def generate_layout(engine, economy_sys) -> Layout:
    layout = Layout()
    layout.split_column(
        Layout(name="header", size=4),
        Layout(name="main"),
        Layout(name="market", size=6)
    )

    # REINO SNAPSHOT (Header)
    top_grid = Table.grid(expand=True)
    top_grid.add_column(ratio=1)
    top_grid.add_column(ratio=2)

    total_gold = sum(a.wealth + a.investment_wealth for a in engine.agents)
    
    # O(1) Access via Bucketed properties
    total_wheat = sum(a.total_wheat for a in engine.agents)
    
    # 3. Agents Detail (v7.0 robustness)
    reyes = [a for a in engine.agents if a.guild == "REY"]
    rei = reyes[0] if reyes else None
    
    if rei:
        rei_panel = Panel(f"Oro: {rei.wealth:.1f} | Inversión: {rei.investment_wealth:.1f}", title=f"👑 {rei.id}")
    else:
        rei_panel = Panel("[red]EXTINTO[/red]", title="👑 REY")
    
    nobles = [a for a in engine.agents if a.guild == "NOBLE"]
    n_panel_content = ""
    for i, n in enumerate(nobles):
        status = f"{n.wealth:.1f}/{n.investment_wealth:.1f}" if n.is_alive else "[red]MUERTO[/red]"
        n_panel_content += f"N{i+1}: {status} | "
    
    noble_panel = Panel(n_panel_content.strip(" | "), title="🏰 NOBLES")
    
    top_grid.add_row(rei_panel, noble_panel)
    header_grid = Table.grid(expand=True)
    header_grid.add_column(justify="left")
    header_grid.add_column(justify="center")
    header_grid.add_column(justify="right")
    
    # Calculate Total Bread O(1)
    reserva_real = len(rei.extra_items) if rei else 0
    
    common_bread = sum(len(a.consumption_items) for a in engine.agents)
    industrial_bread = sum(a.total_investment_bread for a in engine.agents)
    total_bread = common_bread + industrial_bread + reserva_real
    
    phase = engine.time.get_phase()
    header_grid.add_row(
        f"[bold yellow]AUREN REINO Snapshot[/bold yellow]",
        f"[bold cyan]Día {engine.time.day} | Tick {engine.time.tick}[/bold cyan]",
        f"Fase: [bold magenta]{phase}[/bold magenta]"
    )
    header_grid.add_row(
        f"Masa Monetaria (M0): [bold gold1]{total_gold:.0f} M[/bold gold1] | Trigo: [bold green]{total_wheat}[/bold green]",
        f"Reserva Real: [bold orange1]{reserva_real} panes[/bold orange1]",
        f"Pan Total: [bold sandy_brown]{total_bread} u[/bold sandy_brown]"
    )
    
    # Nested Grid for Crowns & Nobles (v7.7)
    final_header = Table.grid(expand=True)
    final_header.add_row(header_grid)
    final_header.add_row(top_grid)
    
    layout["header"].update(Panel(final_header, style="white on black"))

    # AGENT PANEL (Main)
    agent_table = Table(box=box.MINIMAL_DOUBLE_HEAD, expand=True, style="dim")
    agent_table.add_column("ID", style="white", no_wrap=True)
    agent_table.add_column("Gremio", style="cyan")
    agent_table.add_column("Saci", justify="right", style="orange1") 
    agent_table.add_column("Riq(P)", justify="right", style="gold1")
    agent_table.add_column("Riq(I)", justify="right", style="dark_goldenrod")
    agent_table.add_column("Pan(C)", justify="right", style="sandy_brown")
    agent_table.add_column("Stock(T/P)", justify="right", style="green")
    agent_table.add_column("Deuda", justify="right", style="red")
    agent_table.add_column("Reserva", justify="right", style="orange1") 
    agent_table.add_column("Intención", style="italic gray50")

    sorted_agents = sorted(engine.agents, key=lambda x: x.id)
    for a in sorted_agents:
        if not a.is_alive:
            agent_table.add_row(a.id, a.guild, "DEAD", "-", "-", "-", "-", "-", "-")
            continue
            
        # UI OPTIMIZED: Using O(1) bucket counts
        t_count = a.total_wheat
        p_count = a.total_investment_bread
        stock_str = f"{t_count}/{p_count}"
        
        res_count = len(a.extra_items) if a.guild == "REY" else "-"
        
        agent_table.add_row(
            a.id, a.guild, f"{a.hunger:.0f}%", 
            f"{a.wealth:.0f}", f"{a.investment_wealth:.0f}",
            f"{len(a.consumption_items)}", 
            stock_str, f"{a.debt:.0f}", f"{res_count}", a.current_intention
        )
    layout["main"].update(Panel(agent_table, title="Censo Real de Agentes (O(1) Bucket Optimized)"))

    # MARKET DYNAMICS (Bottom)
    market_grid = Table.grid(expand=True)
    market_grid.add_column(ratio=1)
    market_grid.add_column(ratio=1)
    
    p_trigo_str = f"{economy_sys.p_trigo:.2f}"
    if economy_sys.p_trigo > economy_sys.last_p_trigo: p_trigo_str += " [red]▲[/red]"
    elif economy_sys.p_trigo < economy_sys.last_p_trigo: p_trigo_str += " [green]▼[/green]"

    p_pan_retail_val = economy_sys.p_pan_retail
    p_pan_str = f"{p_pan_retail_val:.2f}"
    if p_pan_retail_val > economy_sys.last_p_pan: p_pan_str += " [red]▲[/red]"
    elif p_pan_retail_val < economy_sys.last_p_pan: p_pan_str += " [green]▼[/green]"

    interest_str = f"{economy_sys.p_interest*100:.1f}%"
    
    price_info = f"Precios Mercado: Trigo: {p_trigo_str} | Pan: {p_pan_str}"
    prod_info = f"Oferta Diaria: Trigo: {economy_sys.daily_supply_trigo:.1f} | Pan: {economy_sys.daily_supply_pan:.1f} | [bold yellow]Interés: {interest_str}[/bold yellow]"
    
    market_grid.add_row(Panel(price_info, title="Dinamismo de Precios"), Panel(prod_info, title="Flujo de Suministro"))
    layout["market"].update(market_grid)

    return layout

def run_console_monitor():
    try:
        engine, metrics = bootstrap_simulation()
    except Exception as e:
        console.print_exception()
        return

    engine.tick_delay = 0.05
    economy_sys = next(s for s in engine.systems if isinstance(s, EconomySystem))

    with Live(generate_layout(engine, economy_sys), refresh_per_second=10, screen=True) as live:
        try:
            while True:
                engine.step()
                live.update(generate_layout(engine, economy_sys))
                time.sleep(engine.tick_delay)
        except KeyboardInterrupt:
            pass
        except Exception:
            live.stop()
            console.print("\n[bold red]CRITICAL SIMULATION ERROR:[/bold red]")
            traceback.print_exc()
            sys.exit(1)

if __name__ == "__main__":
    run_console_monitor()
