import pandas as pd
import os

filename = r"C:\Users\sarka.LAPTOP-6OOP8OGC\OneDrive\Desktop\rainfall_prediction\ibtracs_ALL_list_v04r01.csv"

if os.path.exists(filename):
    df = pd.read_csv(filename, header=0, low_memory=False)
    df = df.drop(index=0).reset_index(drop=True)
    
    # Clean column names and text fields
    df.columns = df.columns.str.strip().str.upper()
    df['BASIN'] = df['BASIN'].str.strip()

    # Extract Year safely from ISO_TIME
    df['YEAR'] = pd.to_numeric(df['ISO_TIME'].astype(str).str[:4], errors='coerce')
    
    # Force LAT and LON to be numeric floats
    df['LAT'] = pd.to_numeric(df['LAT'], errors='coerce')
    df['LON'] = pd.to_numeric(df['LON'], errors='coerce')

    # Filter for 'North India' basin between 1990 and 2020
    india_cyclones = df[(df['BASIN'] == 'North India') & (df['YEAR'] >= 1990) & (df['YEAR'] <= 2020)].copy()

    # Keep essential columns and drop rows with missing coordinates
    columns_to_keep = ['SID', 'ISO_TIME', 'LAT', 'LON', 'WMO_WIND', 'WMO_PRES']
    cyclone_filtered = india_cyclones[columns_to_keep].dropna(subset=['LAT', 'LON'])

    # Save fixed CSV
    output_path = r"C:\Users\sarka.LAPTOP-6OOP8OGC\OneDrive\Desktop\rainfall_prediction\india_cyclones_1990_2020.csv"
    cyclone_filtered.to_csv(output_path, index=False)
    print(f"Success! Saved {len(cyclone_filtered)} valid cyclone points.")
else:
    print("Error: CSV file not found.")