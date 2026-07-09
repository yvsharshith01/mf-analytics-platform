import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

def run_simulation():
    print(" Running 5-Year Monte Carlo Simulation...")
    np.random.seed(42)
    initial_nav = 100.0
    days_to_forecast = 252 * 5 
    num_simulations = 1000

    daily_drift = 0.15 / 252
    daily_vol = 0.18 / np.sqrt(252)

    sim_returns = np.random.normal(loc=daily_drift, scale=daily_vol, size=(days_to_forecast, num_simulations))
    nav_paths = np.zeros_like(sim_returns)
    nav_paths[0] = initial_nav

    for t in range(1, days_to_forecast):
        nav_paths[t] = nav_paths[t-1] * np.exp(sim_returns[t])

    median_path = np.median(nav_paths, axis=1)
    upper_95 = np.percentile(nav_paths, 95, axis=1)
    lower_5 = np.percentile(nav_paths, 5, axis=1)

    plt.figure(figsize=(10, 5))
    plt.plot(nav_paths[:, :15], color='gray', alpha=0.15)
    plt.plot(median_path, color='#334FE0', linewidth=2.5, label='Median Projection')
    plt.fill_between(range(days_to_forecast), lower_5, upper_95, color='#8043F2', alpha=0.15, label='90% Confidence Interval')
    
    plt.title('Bluestock Quant: 5-Year Monte Carlo NAV Projection')
    plt.xlabel('Trading Days')
    plt.ylabel('NAV (INR)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    os.makedirs('reports', exist_ok=True)
    plt.savefig('reports/monte_carlo_nav_projection.png', dpi=300, bbox_inches='tight')
    print(" Simulation complete! Chart saved to reports/monte_carlo_nav_projection.png")

if __name__ == "__main__":
    run_simulation()