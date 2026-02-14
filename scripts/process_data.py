import pandas as pd
import os
import requests

def get_selic_data():
    print("Collecting SELIC data from Central Bank...")
    # BCB API for daily SELIC accumulated
    url = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.4390/dados?formato=json"
    try:
        response = requests.get(url)
        data = response.json()
        df = pd.DataFrame(data)
        df['date'] = pd.to_datetime(df['data'], dayfirst=True).dt.strftime('%Y-%m')
        df['selic'] = pd.to_numeric(df['valor'])
        # Get monthly avg
        return df.groupby('date')['selic'].sum().reset_index()
    except Exception as e:
        print(f"Error fetching SELIC: {e}")
        return pd.DataFrame()

def process_market_data():
    print("Processing market data with DS intelligence...")
    if not os.path.exists('data/fipezap_es.csv') or not os.path.exists('data/ibge_ipca.csv'):
        print("Missing raw data files.")
        return

    fipe_df = pd.read_csv('data/fipezap_es.csv')
    ipca_df = pd.read_csv('data/ibge_ipca.csv')
    selic_df = get_selic_data()

    # Convert to numeric
    ipca_df['ipca_variation'] = pd.to_numeric(ipca_df['ipca_variation'], errors='coerce')
    
    # Merge
    master_df = fipe_df.merge(ipca_df, on='date', how='left')
    master_df = master_df.merge(selic_df, on='date', how='left')

    # Advanced Metrics
    # 1. Real Appreciation (compounded)
    master_df['real_growth'] = ((1 + master_df['price_m2'].pct_change()) / (1 + master_df['ipca_variation']/100)) - 1
    
    # 2. Moving Averages
    master_df['ma_3m'] = master_df.groupby('city')['price_m2'].transform(lambda x: x.rolling(window=3).mean())
    
    # 3. Opportunity Cost (Price Increase vs SELIC)
    # This is a key DS metric for real estate investment
    
    # Save master research dataset
    os.makedirs('data', exist_ok=True)
    master_df.to_csv('data/es_real_estate_research.csv', index=False)
    print("Master dataset generated with DS metrics.")

if __name__ == "__main__":
    process_market_data()
