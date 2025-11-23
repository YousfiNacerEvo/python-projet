"""
Utility functions for sales data generation and processing.
"""

import numpy as np
import pandas as pd
from datetime import datetime


def generate_random_sales(min_val, max_val, size):
    """
    Generate random sales data within specified range.
    
    Parameters:
    -----------
    min_val : float
        Minimum sales value
    max_val : float
        Maximum sales value
    size : int
        Number of data points to generate
    
    Returns:
    --------
    numpy.ndarray
        Array of random sales values
    """
    return np.random.uniform(min_val, max_val, size)


def generate_full_dataset():
    """
    Generate full sales dataset for 4 products over 12 months (2025).
    
    Returns:
    --------
    pandas.DataFrame
        DataFrame with columns: Date, Product_A, Product_B, Product_C, Product_D
    """
    # Generate dates for 12 months in 2025
    dates = pd.date_range(start='2025-01-01', end='2025-12-01', freq='MS')
    
    # Generate sales data for each product according to specifications
    product_a = generate_random_sales(50, 100, 12)
    product_b = generate_random_sales(80, 300, 12)
    product_c = generate_random_sales(20, 60, 12)
    product_d = generate_random_sales(10, 50, 12)
    
    # Create DataFrame
    df = pd.DataFrame({
        'Date': dates,
        'Product_A': product_a,
        'Product_B': product_b,
        'Product_C': product_c,
        'Product_D': product_d
    })
    
    # Round sales values to 2 decimal places for readability
    df['Product_A'] = df['Product_A'].round(2)
    df['Product_B'] = df['Product_B'].round(2)
    df['Product_C'] = df['Product_C'].round(2)
    df['Product_D'] = df['Product_D'].round(2)
    
    return df

