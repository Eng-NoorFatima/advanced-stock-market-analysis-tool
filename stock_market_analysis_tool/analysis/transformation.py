import numpy as np

def calculate_returns(df):
    df['Returns'] = df['close'].pct_change()
    df['LogReturns'] = np.log(df['close'] / df['close'].shift(1))
    return df
