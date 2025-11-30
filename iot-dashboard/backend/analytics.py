import pandas as pd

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
    Computes overall summary statistics for each metric.
    """
    stats = {
        'mean': df.mean().to_dict(),
        'min': df.min().to_dict(),
        'max': df.max().to_dict(),
        'std': df.std().to_dict(),
        'count': df.count().to_dict()
    }
    return stats
