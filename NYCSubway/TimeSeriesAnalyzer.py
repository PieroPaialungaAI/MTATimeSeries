import pandas as pd
from nixtla import NixtlaClient
from statsforecast import StatsForecast
from statsforecast.models import AutoARIMA


class TimeSeriesAnalyzer:
    def __init__(self, api_key):
        """
        Initialize TimeSeriesAnalyzer with Nixtla API key.
        
        Args:
            api_key: Nixtla API key for TimeGPT access
        """
        self.api_key = api_key
        self.nixtla_client = NixtlaClient(api_key=api_key)
    
    def _prepare_data(self, df, target_columns, date_col='Date'):
        """
        Convert data to Nixtla format with unique_id.
        
        Args:
            df: DataFrame with time series data
            target_columns: Single column name, list of columns, or 'all'
            date_col: Name of date column
            
        Returns:
            DataFrame in format: unique_id, ds, y
        """
        # Handle 'all' case
        if target_columns == 'all':
            from NYCSubway.data import DataLoader
            target_columns = DataLoader.RIDERSHIP_COLUMNS
        
        # Convert single column to list
        if isinstance(target_columns, str):
            target_columns = [target_columns]
        
        # Create long format with unique_id
        dfs = []
        for col in target_columns:
            temp_df = pd.DataFrame({
                'unique_id': col,
                'ds': df[date_col],
                'y': df[col]
            })
            dfs.append(temp_df)
        
        return pd.concat(dfs, ignore_index=True)
    
    def forecast(self, df, target_columns, horizon=14, date_col='Date', level=[80], train_window=180):
        """
        Forecast using AutoARIMA.
        
        Args:
            df: DataFrame with time series data
            target_columns: Column(s) to forecast
            horizon: Number of periods to forecast (default: 14 days)
            date_col: Name of date column
            level: Confidence levels for prediction intervals (default: [80] for 80%)
            train_window: Number of recent days to use for training (default: 180 days / 6 months)
            
        Returns:
            DataFrame with forecasts and prediction intervals
        """
        # Limit training data to recent window
        if train_window and len(df) > train_window:
            df = df.tail(train_window).copy()
        
        # Prepare data
        nixtla_df = self._prepare_data(df, target_columns, date_col)
        
        # Set frequency (daily data)
        freq = 'D'
        
        # Initialize StatsForecast with AutoARIMA
        # season_length=7 to capture weekly seasonality (weekday vs weekend patterns)
        sf = StatsForecast(
            models=[AutoARIMA(season_length=7)],
            freq=freq
        )
        
        # Fit and forecast with prediction intervals
        forecasts = sf.forecast(df=nixtla_df, h=horizon, level=level)
        
        # Reset index to make unique_id and ds regular columns
        forecasts = forecasts.reset_index()
        
        return forecasts
    
    def detect_anomalies(self, df, target_columns, date_col='Date'):
        """
        Detect anomalies using TimeGPT-1.
        
        Args:
            df: DataFrame with time series data
            target_columns: Column(s) to analyze
            date_col: Name of date column
            
        Returns:
            DataFrame with anomaly detection results
        """
        # Prepare data
        nixtla_df = self._prepare_data(df, target_columns, date_col)
        
        # Detect anomalies using TimeGPT
        anomalies = self.nixtla_client.detect_anomalies(
            nixtla_df,
            freq='D'
        )
        
        return anomalies

