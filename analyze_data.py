import pandas as pd
import json

def analyze_inflation(file_path):
    df = pd.read_excel(file_path)
    print("Columns found in Excel:", [f'"{col}"' for col in df.columns])
    
    # Clean data
    # Some excel files might have spaces in column names
    df.columns = [col.strip() for col in df.columns]
    df = df.rename(columns={'Inflation Rate (%)': 'inflation'})
    
    if 'inflation' not in df.columns:
        # Fallback: if rename failed, try to find a column with 'Inflation' in it
        inflation_cols = [col for col in df.columns if 'Inflation' in col]
        if inflation_cols:
            df = df.rename(columns={inflation_cols[0]: 'inflation'})
    
    df['date'] = pd.to_datetime(df['date'])
    df['year'] = df['date'].dt.year
    
    # Basic Stats
    stats = {
        'average': df['inflation'].mean(),
        'median': df['inflation'].median(),
        'max': {
            'value': df['inflation'].max(),
            'year': int(df.loc[df['inflation'].idxmax(), 'year'])
        },
        'min': {
            'value': df['inflation'].min(),
            'year': int(df.loc[df['inflation'].idxmin(), 'year'])
        },
        'current': {
            'value': df.iloc[-1]['inflation'],
            'year': int(df.iloc[-1]['year'])
        }
    }
    
    # Trends
    df['5yr_avg'] = df['inflation'].rolling(window=5).mean()
    df['change'] = df['inflation'].diff()
    
    # Decades analysis
    df['decade'] = (df['year'] // 10) * 10
    decade_stats = df.groupby('decade')['inflation'].mean().to_dict()
    
    # Key Events/Insights
    # High inflation periods (e.g., above 20%)
    high_inflation_years = df[df['inflation'] > 20][['year', 'inflation']].to_dict(orient='records')
    
    # Volatility (Standard Deviation)
    volatility = df['inflation'].std()
    
    # Overall Growth Trend
    first_val = df.iloc[0]['inflation']
    last_val = df.iloc[-1]['inflation']
    overall_change = last_val - first_val
    
    analysis = {
        'summary': stats,
        'decade_averages': decade_stats,
        'high_inflation_years': high_inflation_years,
        'volatility': volatility,
        'overall_change': overall_change,
        'full_data': df.to_dict(orient='records')
    }
    
    with open('inflation_analysis.json', 'w') as f:
        json.dump(analysis, f, indent=4, default=str)
    
    print("Analysis complete. Data saved to inflation_analysis.json")

if __name__ == "__main__":
    analyze_inflation('Inflation Rate in Nigeria.xlsx')
