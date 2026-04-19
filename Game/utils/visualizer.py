import json
import matplotlib.pyplot as plt
import os

def generate_dashboard(metrics_file="simulation_metrics.json", output_file="Game/dashboard.png"):
    if not os.path.exists(metrics_file):
        print(f"Error: {metrics_file} not found.")
        return

    with open(metrics_file, "r") as f:
        data = json.load(f)

    days = [d["day"] for d in data]
    
    # Setup Figure
    fig, axs = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle("Auren v3.0 - Simulation Metrics Dashboard", fontsize=16, fontweight='bold')

    # 1. Population Survival
    axs[0, 0].plot(days, [d["population_alive"] for d in data], marker='o', color='red', label='Alive Count')
    axs[0, 0].set_title("Population Dynamics")
    axs[0, 0].set_xlabel("Day")
    axs[0, 0].set_ylabel("Agents")
    axs[0, 0].grid(True, alpha=0.3)
    axs[0, 0].legend()

    # 2. Economic Prices
    axs[0, 1].plot(days, [d["price_trigo"] for d in data], marker='s', label='Wheat Price')
    axs[0, 1].plot(days, [d["price_pan"] for d in data], marker='^', label='Bread Price')
    axs[0, 1].set_title("Market Dynamics (Walrasian)")
    axs[0, 1].set_xlabel("Day")
    axs[0, 1].set_ylabel("Monedas (M)")
    axs[0, 1].grid(True, alpha=0.3)
    axs[0, 1].legend()

    # 3. Biology (Avg Stats)
    axs[1, 0].plot(days, [d["avg_hunger"] for d in data], label='Avg Hunger', color='orange')
    axs[1, 0].plot(days, [d["avg_energy"] for d in data], label='Avg Energy', color='blue')
    axs[1, 0].plot(days, [d["avg_thirst"] for d in data], label='Avg Thirst', color='cyan')
    axs[1, 0].set_title("Average Biological Needs")
    axs[1, 0].set_xlabel("Day")
    axs[1, 0].set_ylabel("Metric Value (0-100 / Liters)")
    axs[1, 0].grid(True, alpha=0.3)
    axs[1, 0].legend()

    # 4. Inventory Stocks
    axs[1, 1].bar(days, [d["total_bread_inventory"] for d in data], alpha=0.6, label='Global Bread', color='brown')
    axs[1, 1].plot(days, [d["total_wheat_inventory"] for d in data], label='Global Wheat', color='green', marker='x')
    axs[1, 1].set_title("Resources & Supply")
    axs[1, 1].set_xlabel("Day")
    axs[1, 1].set_ylabel("Units")
    axs[1, 1].grid(True, alpha=0.3)
    axs[1, 1].legend()

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.savefig(output_file)
    print(f"Dashboard saved as {output_file}")

if __name__ == "__main__":
    generate_dashboard()
