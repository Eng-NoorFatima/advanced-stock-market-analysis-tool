def add_descriptors(df):
    # Placeholder for additional metrics
    df['SMA'] = df['close'].rolling(window=10).mean() # Simple moving average example
    return df
