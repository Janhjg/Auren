import sys
import os
sys.path.append(os.getcwd())
from Game.main import bootstrap_simulation

def debug():
    try:
        print("Starting Auren Debug Run (No TUI)...")
        engine, metrics = bootstrap_simulation()
        for i in range(2750):
            if i % 550 == 0: print(f"\n--- STARTING DAY {i//550 + 1} ---")
            engine.step()
        print("\nSuccess: First 5 days executed without crash.")
    except Exception as e:
        print("\n--- CRASH DETECTED ---")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    debug()
