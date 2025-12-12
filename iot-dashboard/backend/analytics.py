import pandas as pd
import numpy as np
from scipy import stats as scipy_stats

def aggregate_data(df: pd.DataFrame, freq: str = '1T') -> pd.DataFrame:
    """
    Resamples sensor data over a given time frequency and computes aggregates.
    Assumes the DataFrame has a DatetimeIndex.
    """
    if not isinstance(df.index, pd.DatetimeIndex):
        if 'timestamp' in df.columns:
            df = df.set_index('timestamp')
            if not isinstance(df.index, pd.DatetimeIndex):
                df.index = pd.to_datetime(df.index)
        else:
            raise TypeError("DataFrame must have a DatetimeIndex or a 'timestamp' column.")

    agg_df = df.resample(freq).agg(['mean', 'min', 'max', 'std', 'count'])
    # Flatten the multi-level columns
    agg_df.columns = ['_'.join(col).strip() for col in agg_df.columns.values]
    return agg_df

def summary_statistics(df: pd.DataFrame) -> dict:
    """
    Computes overall summary statistics for each numeric metric using NumPy.
    """
    # Select only numeric columns for statistics
    numeric_df = df.select_dtypes(include=np.number)
    
    stats = {
        'mean': np.mean(numeric_df, axis=0).to_dict(),
        'min': np.min(numeric_df, axis=0).to_dict(),
        'max': np.max(numeric_df, axis=0).to_dict(),
        'std': np.std(numeric_df, axis=0).to_dict(),
        'count': len(numeric_df)
    }
    return stats

def detect_anomalies_zscore(df: pd.DataFrame, metric: str, threshold: float = 3.0) -> pd.DataFrame:
    """
    Identifies anomalies in a specific metric column using the Z-score method.
    
    Args:
        df (pd.DataFrame): The input DataFrame.
        metric (str): The name of the column to analyze for anomalies.
        threshold (float): The Z-score threshold to classify a data point as an anomaly.
        
    Returns:
        pd.DataFrame: A DataFrame containing the anomalous data points.
    """
    if metric not in df.columns:
        raise ValueError(f"Metric '{metric}' not found in DataFrame columns.")
        
    # Using numpy to calculate Z-scores for robustness
    z_scores = np.abs(scipy_stats.zscore(df[metric]))
    
    # Identify anomalies
    anomalies = df[z_scores > threshold]
    
    return anomalies

