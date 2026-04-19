import time
from Game.main import bootstrap_simulation
from Game.systems.economy import EconomySystem

def run_console_simple():
    engine, metrics = bootstrap_simulation()
    engine.tick_delay = 0.02 # 20ms
    economy_sys = next(s for s in engine.systems if isinstance(s, EconomySystem))

    print(f"{'Day':<5} | {'Tick':<5} | {'Phase':<15} | {'Alive':<8} | {'WheatInHand':<12} | {'P_Pan':<10}")
    print("-" * 75)

    try:
        for _ in range(5500):
            engine.step()
            if engine.time.tick % 50 == 0:
                alive = len([a for a in engine.agents if a.is_alive])
                phase = engine.time.get_phase()
                # Calculate total wheat held by Bakers
                baker_wheat = sum([a.total_wheat for a in engine.agents if a.guild == "PANADERO"])
                print(f"{engine.time.day:<5} | {engine.time.tick:<5} | {phase:<15} | {alive:<8} | {baker_wheat:<12.1f} | {economy_sys.p_pan_retail:<10.2f}")
            time.sleep(engine.tick_delay)
    except KeyboardInterrupt:
        print("\nMonitor stopped.")

if __name__ == "__main__":
    run_console_simple()
