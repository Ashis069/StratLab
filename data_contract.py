"""
Data contract for time series market data

This Module define
- Required and optional columns
- Validation rules
- Failure behaviour

"""


import pandas as pd


REQUIRED_COLUMNS = {
    "timestamps" : "datetime64[ns]",
    "price" : "float"
}

OPTIONAL_COLUMNS = {
    "volumes" : "float" ,
    "market_cap" : "float"
}


def validate_contract(df : pd.DataFrame) -> pd.DataFrame:
    """
    validates whether a dataframe follows the data contract.

    Rules:
    - required columns must be exist
    - required columns must not contain nulls
    - timestamps must be sorted

    """
    # Check for  required columns exist
    for col in REQUIRED_COLUMNS:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")
        
    # Check for null values in required columns
    for col in REQUIRED_COLUMNS:
        if df[col].isnull().any():
            raise ValueError(f"Missing required column: {col}")
        
    # sort the dataframe according to timestamps
    df = df.sort_values("timestamps")
        
    
    return df