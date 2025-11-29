import pandas as pd
from pathlib import Path


class DataLoader:
    # All ridership/traffic columns available for prediction
    RIDERSHIP_COLUMNS = [
        'Subways: Total Estimated Ridership',
        'Buses: Total Estimated Ridership',
        'LIRR: Total Estimated Ridership',
        'Metro-North: Total Estimated Ridership',
        'Access-A-Ride: Total Scheduled Trips',
        'Bridges and Tunnels: Total Traffic',
        'Staten Island Railway: Total Estimated Ridership'
    ]
    
    def __init__(self, data_path=None):
        """
        Initialize DataLoader with MTA data.
        
        Args:
            data_path: Path to mta_data.csv. If None, uses default location.
        """
        if data_path is None:
            data_path = Path(__file__).parent.parent / "rawdata" / "mta_data.csv"
        
        self.data_path = Path(data_path)
        self.df = None
        self.load_data()
    
    def load_data(self):
        """Load and prepare MTA data."""
        self.df = pd.read_csv(self.data_path)
        
        # Clean column names
        self.df.columns = self.df.columns.str.strip()
        
        # Convert date column
        self.df['Date'] = pd.to_datetime(self.df['Date'])
        
        # Clean all ridership columns (remove commas and convert to int)
        for col in self.RIDERSHIP_COLUMNS:
            self.df[col] = self.df[col].str.replace(',', '').astype(int)
    
    def get_timeseries(self, column='Subways: Total Estimated Ridership'):
        """
        Get time series data in Nixtla format (ds, y).
        
        Args:
            column: Column to use as target variable (must be one of RIDERSHIP_COLUMNS)
            
        Returns:
            DataFrame with columns 'ds' (date) and 'y' (value)
        """
        if column not in self.RIDERSHIP_COLUMNS:
            raise ValueError(f"Column must be one of: {self.RIDERSHIP_COLUMNS}")
        
        return pd.DataFrame({
            'ds': self.df['Date'],
            'y': self.df[column]
        })
    
    def get_all_ridership(self):
        """
        Get all ridership columns in a clean format.
        
        Returns:
            DataFrame with Date and all ridership columns
        """
        return self.df[['Date'] + self.RIDERSHIP_COLUMNS]
    
    def get_data(self):
        """Return the full dataframe."""
        return self.df

