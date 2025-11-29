import matplotlib.pyplot as plt 
import numpy as np 
import pandas as pd


# Approved Nixtla color palette for blog posts
LIME = '#98FE09'
CYAN = '#02FEFA'
BLUE = '#0E00F8'
WHITE = 'white'

# Color palette list for easy cycling through colors
NIXTLA_COLORS = [LIME, CYAN, BLUE, WHITE]


def set_dark_theme():
    """
    Set dark theme for matplotlib plots with approved Nixtla color palette.
    
    Line plots will automatically cycle through:
    - LIME (#98FE09)
    - CYAN (#02FEFA)
    - BLUE (#0E00F8)
    - WHITE
    """
    plt.style.use('dark_background')
    plt.rcParams['axes.facecolor'] = '#121212'
    plt.rcParams['figure.facecolor'] = '#121212'
    plt.rcParams['savefig.facecolor'] = '#121212'
    plt.rcParams['axes.edgecolor'] = 'white'
    plt.rcParams['axes.labelcolor'] = 'white'
    plt.rcParams['xtick.color'] = 'white'
    plt.rcParams['ytick.color'] = 'white'
    plt.rcParams['text.color'] = 'white'
    plt.rcParams['legend.edgecolor'] = 'white'
    
    # Set the default color cycle for line plots
    plt.rcParams['axes.prop_cycle'] = plt.cycler(color=NIXTLA_COLORS)


def plot_timeseries(df, columns, date_col='Date', start_date=None, end_date=None, 
                    figsize=(12, 6), title=None, ylabel='Ridership'):
    """
    Plot time series data with dark theme.
    
    Args:
        df: DataFrame with time series data
        columns: Single column name (str) or list of column names to plot
        date_col: Name of the date column (default: 'Date')
        start_date: Start date for filtering (str or datetime)
        end_date: End date for filtering (str or datetime)
        figsize: Figure size (default: (12, 6))
        title: Plot title (optional)
        ylabel: Y-axis label (default: 'Ridership')
    
    Returns:
        fig, ax: Matplotlib figure and axes objects
    """
    set_dark_theme()
    
    # Make columns a list if it's a single string
    if isinstance(columns, str):
        columns = [columns]
    
    # Filter by date range
    df_plot = df.copy()
    if start_date:
        df_plot = df_plot[df_plot[date_col] >= pd.to_datetime(start_date)]
    if end_date:
        df_plot = df_plot[df_plot[date_col] <= pd.to_datetime(end_date)]
    
    # Create plot
    fig, ax = plt.subplots(figsize=figsize)
    
    # Plot each column
    for col in columns:
        ax.plot(df_plot[date_col], df_plot[col], label=col, linewidth=2)
    
    # Formatting
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel(ylabel, fontsize=12)
    if title:
        ax.set_title(title, fontsize=14)
    
    if len(columns) > 1:
        ax.legend()
    
    plt.tight_layout()
    return fig, ax

