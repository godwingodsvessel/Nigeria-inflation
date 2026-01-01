import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import json
import os

# Set style
plt.style.use('dark_background')
sns.set_palette("viridis") # Viridis is good for forest themes
sns.set_style("whitegrid", {"axes.facecolor": "#0a120b", "grid.color": ".1", "figure.facecolor": "#0a120b"})

def generate_visuals(json_path):
    with open(json_path, 'r') as f:
        data = json.load(f)
    
    df = pd.DataFrame(data['full_data'])
    df['date'] = pd.to_datetime(df['date'])
    
    # Create directory for images
    os.makedirs('visualizations', exist_ok=True)
    
    # 1. Historical Trend
    plt.figure(figsize=(12, 6))
    plt.plot(df['year'], df['inflation'], color='#2ecc71', linewidth=3)
    plt.fill_between(df['year'], df['inflation'], color='#2ecc71', alpha=0.1)
    plt.title('Nigeria Historical Inflation Rate (1960 - 2019)', fontsize=16, pad=20, color='#e8f5e9')
    plt.xlabel('Year', fontsize=12, color='#9db2a2')
    plt.ylabel('Inflation Rate (%)', fontsize=12, color='#9db2a2')
    plt.axhline(0, color='white', linestyle='--', alpha=0.2)
    # Highlight peak
    peak_year = data['summary']['max']['year']
    peak_val = data['summary']['max']['value']
    plt.annotate(f'Peak: {peak_val:.1f}% ({peak_year})', 
                 xy=(peak_year, peak_val), xytext=(peak_year-10, peak_val+5),
                 arrowprops=dict(facecolor='white', shrink=0.05, width=1, headwidth=8),
                 fontsize=10, color='white')
    plt.grid(True, alpha=0.05)
    plt.tight_layout()
    plt.savefig('visualizations/historical_trend.png', dpi=300)
    plt.close()
    
    # 2. Decade Averages
    decades = list(data['decade_averages'].keys())
    averages = list(data['decade_averages'].values())
    labels = [f"{d}s" for d in decades]
    
    plt.figure(figsize=(10, 6))
    # Forest colors: Sage, Emerald, Moss, Dark green
    forest_colors = ['#a3d9a5', '#2ecc71', '#1e5631', '#ff6b6b', '#2ecc71', '#1e5631']
    bars = plt.bar(labels, averages, color=forest_colors)
    plt.title('Average Inflation Rate by Decade', fontsize=16, pad=20, color='#e8f5e9')
    plt.ylabel('Average Inflation (%)', fontsize=12, color='#9db2a2')
    
    # Add values on top of bars
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 1, f'{yval:.1f}%', ha='center', va='bottom', color='white', weight='bold')
    
    plt.grid(axis='y', alpha=0.05)
    plt.tight_layout()
    plt.savefig('visualizations/decade_performance.png', dpi=300)
    plt.close()
    
    # 3. Volatility (YoY Changes) - Last 20 Years
    df_last20 = df.tail(20)
    plt.figure(figsize=(12, 6))
    colors = ['#ff6b6b' if x >= 0 else '#a3d9a5' for x in df_last20['change'].fillna(0)]
    plt.bar(df_last20['year'], df_last20['change'].fillna(0), color=colors)
    plt.title('Year-over-Year Change in Inflation (Last 20 Years)', fontsize=16, pad=20, color='#e8f5e9')
    plt.xlabel('Year', fontsize=12, color='#9db2a2')
    plt.ylabel('Change in Inflation (%)', fontsize=12, color='#9db2a2')
    plt.axhline(0, color='white', linewidth=1, alpha=0.3)
    plt.grid(True, alpha=0.05)
    plt.tight_layout()
    plt.savefig('visualizations/yoy_volatility.png', dpi=300)
    plt.close()
    
    print("Visualizations generated in 'visualizations' folder.")

def generate_summary(json_path):
    with open(json_path, 'r') as f:
        data = json.load(f)
    
    # Summary Dashboard (Picture 1: Key Metrics & Historical Peaks)
    fig = plt.figure(figsize=(16, 10))
    fig.patch.set_facecolor('#0a120b')
    
    # 1. Main Headline & Metrics
    plt.suptitle('NIGERIA INFLATION EXECUTIVE SUMMARY (1960 - 2019)', 
                 fontsize=24, color='#2ecc71', weight='bold', y=0.95)
    
    # Create grid for subplots
    gs = fig.add_gridspec(2, 3, height_ratios=[1, 1.2])
    
    # Indicators as Text Box
    ax_text = fig.add_subplot(gs[0, 0])
    ax_text.axis('off')
    summary_text = (
        f"HISTORICAL OVERVIEW\n\n"
        f"AVG INFLATION: {data['summary']['average']:.1f}%\n"
        f"HISTORICAL PEAK: {data['summary']['max']['value']:.1f}% ({data['summary']['max']['year']})\n"
        f"HISTORICAL LOW: {data['summary']['min']['value']:.1f}% ({data['summary']['min']['year']})\n"
        f"VOLATILITY (SD): {data['volatility']:.1f}%\n"
        f"OVERALL TREND: Elevated but Stabilizing"
    )
    ax_text.text(0, 0.5, summary_text, color='white', fontsize=16, 
                bbox=dict(facecolor='#141e14', edgecolor='#2ecc71', boxstyle='round,pad=1.5'))

    # Decade Comparison
    ax_decade = fig.add_subplot(gs[0, 1:])
    decades = list(data['decade_averages'].keys())
    averages = list(data['decade_averages'].values())
    labels = [f"{d}s" for d in decades]
    colors = sns.color_palette("Greens_r", len(decades))
    
    ax_decade.barh(labels, averages, color=colors)
    ax_decade.set_title('Decade-by-Decade Stability Analysis', color='#e8f5e9', fontsize=14)
    ax_decade.set_xlabel('Avg Inflation (%)', color='#9db2a2')
    ax_decade.tick_params(colors='white')
    for i, v in enumerate(averages):
        ax_decade.text(v + 1, i, f"{v:.1f}%", color='white', va='center', weight='bold')

    # Full Trend line at the bottom
    ax_trend = fig.add_subplot(gs[1, :])
    df = pd.DataFrame(data['full_data'])
    ax_trend.plot(df['year'], df['inflation'], color='#2ecc71', linewidth=2.5)
    ax_trend.fill_between(df['year'], df['inflation'], color='#2ecc71', alpha=0.1)
    ax_trend.set_title('Historical Trajectory & Volatility Mapping', color='#e8f5e9', fontsize=14)
    ax_trend.tick_params(colors='white')
    ax_trend.grid(True, alpha=0.05)
    
    # Highlight 90s Hyperinflation
    ax_trend.axvspan(1988, 1996, color='#ff6b6b', alpha=0.1, label='Hyperinflation Era')
    ax_trend.legend(facecolor='#0a120b', edgecolor='white', labelcolor='white')

    plt.tight_layout(rect=[0, 0.03, 1, 0.92])
    plt.savefig('visualizations/executive_summary_1.png', dpi=300, facecolor='#0a120b')
    plt.close()

    # Picture 2: Distribution & Volatility Deep Dive
    plt.figure(figsize=(14, 8), facecolor='#0a120b')
    
    # Distribution of inflation rates
    plt.subplot(1, 2, 1)
    sns.histplot(df['inflation'], kde=True, color='#2ecc71', bins=15)
    plt.title('Inflation Rate Frequency Distribution', color='#e8f5e9', fontsize=14)
    plt.xlabel('Inflation (%)', color='#9db2a2')
    plt.ylabel('Frequency (Years)', color='#9db2a2')
    plt.tick_params(colors='white')

    # Box plot of decades
    plt.subplot(1, 2, 2)
    sns.boxplot(data=df, x='decade', y='inflation', palette='Greens')
    plt.title('Volatility Spread by Decade', color='#e8f5e9', fontsize=14)
    plt.xlabel('Decade', color='#9db2a2')
    plt.ylabel('Inflation Range (%)', color='#9db2a2')
    plt.tick_params(colors='white')
    
    plt.suptitle('NIGERIA INFLATION: STATISTICAL DISTRIBUTION & SPREAD', 
                 fontsize=20, color='#2ecc71', weight='bold', y=0.98)
    
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.savefig('visualizations/executive_summary_2.png', dpi=300, facecolor='#0a120b')
    plt.close()
    
    print("Summary visualizations generated.")

if __name__ == "__main__":
    generate_visuals('inflation_analysis.json')
    generate_summary('inflation_analysis.json')
