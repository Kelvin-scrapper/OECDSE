import os
import pandas as pd
import csv # Import the csv library for more control over writing

# Step 1: Hardcode the exact two-level header structure.
# The descriptive headers are now clean strings without quotes.

ALL_HEADER_PAIRS = [
    # --- National Currency Columns ---
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.AUS.A', 'Social Expenditure, National currency, at current prices, in millions, Australia'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.AUT.A', 'Social Expenditure, National currency, at current prices, in millions, Austria'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.BEL.A', 'Social Expenditure, National currency, at current prices, in millions, Belgium'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.CAN.A', 'Social Expenditure, National currency, at current prices, in millions, Canada'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.CHL.A', 'Social Expenditure, National currency, at current prices, in millions, Chile'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.CZE.A', 'Social Expenditure, National currency, at current prices, in millions, Czech Republic'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.DNK.A', 'Social Expenditure, National currency, at current prices, in millions, Denmark'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.EST.A', 'Social Expenditure, National currency, at current prices, in millions, Estonia'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.FIN.A', 'Social Expenditure, National currency, at current prices, in millions, Finland'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.FRA.A', 'Social Expenditure, National currency, at current prices, in millions, France'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.DEU.A', 'Social Expenditure, National currency, at current prices, in millions, Germany'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.GRC.A', 'Social Expenditure, National currency, at current prices, in millions, Greece'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.HUN.A', 'Social Expenditure, National currency, at current prices, in millions, Hungary'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.ISL.A', 'Social Expenditure, National currency, at current prices, in millions, Iceland'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.IRL.A', 'Social Expenditure, National currency, at current prices, in millions, Ireland'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.ISR.A', 'Social Expenditure, National currency, at current prices, in millions, Israel'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.ITA.A', 'Social Expenditure, National currency, at current prices, in millions, Italy'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.JPN.A', 'Social Expenditure, National currency, at current prices, in millions, Japan'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.KOR.A', 'Social Expenditure, National currency, at current prices, in millions, Korea'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.LUX.A', 'Social Expenditure, National currency, at current prices, in millions, Luxembourg'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.MEX.A', 'Social Expenditure, National currency, at current prices, in millions, Mexico'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.NLD.A', 'Social Expenditure, National currency, at current prices, in millions, Netherlands'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.NZL.A', 'Social Expenditure, National currency, at current prices, in millions, New Zealand'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.NOR.A', 'Social Expenditure, National currency, at current prices, in millions, Norway'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.POL.A', 'Social Expenditure, National currency, at current prices, in millions, Poland'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.PRT.A', 'Social Expenditure, National currency, at current prices, in millions, Portugal'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.SVK.A', 'Social Expenditure, National currency, at current prices, in millions, Slovak Republic'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.SVN.A', 'Social Expenditure, National currency, at current prices, in millions, Slovenia'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.ESP.A', 'Social Expenditure, National currency, at current prices, in millions, Spain'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.SWE.A', 'Social Expenditure, National currency, at current prices, in millions, Sweden'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.CHE.A', 'Social Expenditure, National currency, at current prices, in millions, Switzerland'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.TUR.A', 'Social Expenditure, National currency, at current prices, in millions, Turkey'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.GBR.A', 'Social Expenditure, National currency, at current prices, in millions, United Kingdom'),
    ('OECDSE.NATIONALCURRENCYATCURRENTPRICES.USA.A', 'Social Expenditure, National currency, at current prices, in millions, United States'),
    # --- GDP Percentage Columns ---
    ('OECDSE.GDPPERCENTAGE.AUS.A', 'Social Expenditure, In percentage of Gross Domestic Product, Australia'),
    ('OECDSE.GDPPERCENTAGE.AUT.A', 'Social Expenditure, In percentage of Gross Domestic Product, Austria'),
    ('OECDSE.GDPPERCENTAGE.BEL.A', 'Social Expenditure, In percentage of Gross Domestic Product, Belgium'),
    ('OECDSE.GDPPERCENTAGE.CAN.A', 'Social Expenditure, In percentage of Gross Domestic Product, Canada'),
    ('OECDSE.GDPPERCENTAGE.CHL.A', 'Social Expenditure, In percentage of Gross Domestic Product, Chile'),
    ('OECDSE.GDPPERCENTAGE.CZE.A', 'Social Expenditure, In percentage of Gross Domestic Product, Czech Republic'),
    ('OECDSE.GDPPERCENTAGE.DNK.A', 'Social Expenditure, In percentage of Gross Domestic Product, Denmark'),
    ('OECDSE.GDPPERCENTAGE.EST.A', 'Social Expenditure, In percentage of Gross Domestic Product, Estonia'),
    ('OECDSE.GDPPERCENTAGE.FIN.A', 'Social Expenditure, In percentage of Gross Domestic Product, Finland'),
    ('OECDSE.GDPPERCENTAGE.FRA.A', 'Social Expenditure, In percentage of Gross Domestic Product, France'),
    ('OECDSE.GDPPERCENTAGE.DEU.A', 'Social Expenditure, In percentage of Gross Domestic Product, Germany'),
    ('OECDSE.GDPPERCENTAGE.GRC.A', 'Social Expenditure, In percentage of Gross Domestic Product, Greece'),
    ('OECDSE.GDPPERCENTAGE.HUN.A', 'Social Expenditure, In percentage of Gross Domestic Product, Hungary'),
    ('OECDSE.GDPPERCENTAGE.ISL.A', 'Social Expenditure, In percentage of Gross Domestic Product, Iceland'),
    ('OECDSE.GDPPERCENTAGE.IRL.A', 'Social Expenditure, In percentage of Gross Domestic Product, Ireland'),
    ('OECDSE.GDPPERCENTAGE.ISR.A', 'Social Expenditure, In percentage of Gross Domestic Product, Israel'),
    ('OECDSE.GDPPERCENTAGE.ITA.A', 'Social Expenditure, In percentage of Gross Domestic Product, Italy'),
    ('OECDSE.GDPPERCENTAGE.JPN.A', 'Social Expenditure, In percentage of Gross Domestic Product, Japan'),
    ('OECDSE.GDPPERCENTAGE.KOR.A', 'Social Expenditure, In percentage of Gross Domestic Product, Korea'),
    ('OECDSE.GDPPERCENTAGE.LUX.A', 'Social Expenditure, In percentage of Gross Domestic Product, Luxembourg'),
    ('OECDSE.GDPPERCENTAGE.MEX.A', 'Social Expenditure, In percentage of Gross Domestic Product, Mexico'),
    ('OECDSE.GDPPERCENTAGE.NLD.A', 'Social Expenditure, In percentage of Gross Domestic Product, Netherlands'),
    ('OECDSE.GDPPERCENTAGE.NZL.A', 'Social Expenditure, In percentage of Gross Domestic Product, New Zealand'),
    ('OECDSE.GDPPERCENTAGE.NOR.A', 'Social Expenditure, In percentage of Gross Domestic Product, Norway'),
    ('OECDSE.GDPPERCENTAGE.POL.A', 'Social Expenditure, In percentage of Gross Domestic Product, Poland'),
    ('OECDSE.GDPPERCENTAGE.PRT.A', 'Social Expenditure, In percentage of Gross Domestic Product, Portugal'),
    ('OECDSE.GDPPERCENTAGE.SVK.A', 'Social Expenditure, In percentage of Gross Domestic Product, Slovak Republic'),
    ('OECDSE.GDPPERCENTAGE.SVN.A', 'Social Expenditure, In percentage of Gross Domestic Product, Slovenia'),
    ('OECDSE.GDPPERCENTAGE.ESP.A', 'Social Expenditure, In percentage of Gross Domestic Product, Spain'),
    ('OECDSE.GDPPERCENTAGE.SWE.A', 'Social Expenditure, In percentage of Gross Domestic Product, Sweden'),
    ('OECDSE.GDPPERCENTAGE.CHE.A', 'Social Expenditure, In percentage of Gross Domestic Product, Switzerland'),
    ('OECDSE.GDPPERCENTAGE.TUR.A', 'Social Expenditure, In percentage of Gross Domestic Product, Turkey'),
    ('OECDSE.GDPPERCENTAGE.GBR.A', 'Social Expenditure, In percentage of Gross Domestic Product, United Kingdom'),
    ('OECDSE.GDPPERCENTAGE.USA.A', 'Social Expenditure, In percentage of Gross Domestic Product, United States')
]

def is_oecd_source_file(filepath):
    """Checks if a CSV file is a valid OECD source file for transformation."""
    try:
        header = pd.read_csv(filepath, nrows=0).columns.tolist()
        required_cols = {'REF_AREA', 'TIME_PERIOD', 'UNIT_MEASURE', 'PRICE_BASE', 'OBS_VALUE', 'OBS_STATUS'}
        return required_cols.issubset(set(header))
    except Exception:
        return False

def transform_oecd_data_final(source_filepath, output_filepath):
    """
    Transforms a long-format OECD data file into a wide-format CSV using a
    hardcoded, standardized two-header structure without quotes.
    """
    print(f"Processing '{os.path.basename(source_filepath)}'...")
    
    df = pd.read_csv(source_filepath)
    df_filtered = df[df['OBS_STATUS'] == 'A'].copy()
    df_filtered = df_filtered[df_filtered['UNIT_MEASURE'].isin(['PT_B1GQ', 'XDC'])]
    df_filtered = df_filtered[~((df_filtered['UNIT_MEASURE'] == 'XDC') & (df_filtered['PRICE_BASE'] != 'V'))]

    if df_filtered.empty:
        print("  - No valid data found after filtering. Skipping file.")
        return

    measure_map = {
        'PT_B1GQ': 'GDPPERCENTAGE',
        'XDC': 'NATIONALCURRENCYATCURRENTPRICES'
    }
    df_filtered['measure_code'] = df_filtered['UNIT_MEASURE'].map(measure_map)
    df_filtered['pivot_key'] = 'OECDSE.' + df_filtered['measure_code'] + '.' + df_filtered['REF_AREA'] + '.A'

    wide_df = df_filtered.pivot(
        index='TIME_PERIOD',
        columns='pivot_key',
        values='OBS_VALUE'
    )
    
    # Extract just the coded headers from our template for reindexing.
    coded_headers_ordered = [pair[0] for pair in ALL_HEADER_PAIRS]
    
    # Reindex to enforce the exact column structure.
    final_df = wide_df.reindex(columns=coded_headers_ordered)
    
    # --- NEW SAVING LOGIC ---
    print(f"  - Saving transformed data to '{os.path.basename(output_filepath)}'")
    
    # Manually construct the header rows as strings
    header_row_1 = ',' + ','.join([pair[0] for pair in ALL_HEADER_PAIRS])
    header_row_2 = ',' + ','.join([f'"{pair[1]}"' for pair in ALL_HEADER_PAIRS])

    with open(output_filepath, 'w', newline='', encoding='utf-8') as f:
        # Write the two header rows manually
        f.write(header_row_1 + '\n')
        f.write(header_row_2 + '\n')
        
        # Use pandas to_csv to write the data part, without the headers
        final_df.to_csv(f, header=False)

    print(f"  - Successfully created file.")

# --- MAIN SCRIPT EXECUTION ---
if __name__ == "__main__":
    start_directory = '.' 
    print(f"Starting scan in directory: '{os.path.abspath(start_directory)}'\n")
    processed_files = 0
    
    for root, dirs, files in os.walk(start_directory):
        for filename in files:
            if filename.endswith('.csv'):
                if '_recreated' in filename:
                    continue

                source_filepath = os.path.join(root, filename)
                
                if is_oecd_source_file(source_filepath):
                    base_name = os.path.splitext(filename)[0]
                    output_filename = f"OECDSE_output.csv"
                    output_filepath = os.path.join(root, output_filename)
                    
                    transform_oecd_data_final(source_filepath, output_filepath)
                    processed_files += 1
                else:
                    print(f"Skipping '{filename}' - does not appear to be a valid OECD source file.")
    
    print(f"\nScan complete. Processed {processed_files} file(s).")