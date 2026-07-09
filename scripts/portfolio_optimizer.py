import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

def optimize_portfolio():
    print(" Calculating Markowitz Efficient Frontier...")
    np.random.seed(42)
    funds = ['SBI Bluechip', 'ICICI Bluechip', 'Nippon Large Cap', 'Axis Bluechip', 'Kotak Bluechip']
    num_portfolios = 3000
    
    returns = np.random.normal(loc=0.14/252, scale=0.15/np.sqrt(252), size=(252, 5))
    df = pd.DataFrame(returns, columns=funds)
    
    results = np.zeros((3, num_portfolios))
    for i in range(num_portfolios):
        w = np.random.random(5)
        w /= np.sum(w)
        p_ret = np.sum(df.mean() * w) * 252
        p_std = np.sqrt(np.dot(w.T, np.dot(df.cov() * 252, w)))
        
        results[0,i] = p_ret
        results[1,i] = p_std
        results[2,i] = (p_ret - 0.065) / p_std 

    plt.figure(figsize=(10, 5))
    plt.scatter(results[1,:], results[0,:], c=results[2,:], cmap='plasma', s=10)
    plt.colorbar(label='Sharpe Ratio')
    plt.title('Bluestock Quant: Markowitz Portfolio Optimization')
    plt.xlabel('Annualized Volatility (Risk)')
    plt.ylabel('Expected Return')
    
    os.makedirs('reports', exist_ok=True)
    plt.savefig('reports/efficient_frontier_chart.png', dpi=300, bbox_inches='tight')
    print(" Optimization complete! Chart saved to reports/efficient_frontier_chart.png")

if __name__ == "__main__":
    optimize_portfolio()