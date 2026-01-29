from termcolor import colored
from tabulate import tabulate as tab
import pandas as pd

# --- Extraction Section ---

# Replace 'data.csv' with your actual file name
filename = 'ncr_ride_bookings.csv'

try:
    df = pd.read_csv(filename)

    # Using your specific syntax for header and table display
    print(colored('\nExtracted Data...........', 'red'))
    print(tab(df.head(500), headers='keys', tablefmt='psql', showindex=False))

    # --- Cleaning Section ---
    # We will add cleaning concepts below this line
    total_records =len(df)
    print(colored(f'\nTotal number of Records in the dif: {total_records}', 'blue'))

    # --- Logic 1: Remove rows where ALL column values are NULL ---

    # how='all' ensures we only drop the row if every column is NaN
    df_logic1 = df.dropna(how='all')

    print(colored('\nLogic 1: Removed rows where ALL columns were NULL...........', 'red'))

    # Printing the count for this specific new dataframe
    print(colored(f'Total number of records after Logic 1: {len(df_logic1)}', 'blue'))

    # --- Logic 2: Remove rows if a PARTICULAR column value is NULL ---

    # We use subset=['vehicle type'] to focus only on that specific column.
    # If 'vehicle type' is empty, the whole row is removed in this new dataframe.
    df_logic2 = df.dropna(subset=['Vehicle Type'])

    print(colored('\nLogic 2: Removed rows where "vehicle type" was NULL...........', 'red'))

    # Printing the count for this specific new dataframe
    print(colored(f'Total number of records after Logic 2: {len(df_logic2)}', 'blue'))


    # --- Logic 3: Remove rows if 2 specific column values are NULL ---

    # Using the exact column names from your file: 'Vehicle Type' and 'Booking ID'
    target_cols_2 = ['Vehicle Type', 'Booking ID']

    # This creates a separate dataframe and drops rows where either column is NULL
    df_logic3 = df.dropna(subset=target_cols_2)

    print(colored('\nLogic 3: Removed rows where "Vehicle Type" or "Booking ID" were NULL...........', 'red'))

    # Printing the total for this specific dataframe
    print(colored(f'Total number of records after Logic 3: {len(df_logic3)}', 'blue'))

    # --- Logic 4: Remove rows if 3 specific column values are NULL ---

    # Using three specific columns from your file
    target_cols_3 = ['Vehicle Type', 'Booking ID', 'Customer ID']

    # This creates another separate dataframe for this logic
    df_logic4 = df.dropna(subset=target_cols_3)

    print(colored('\nLogic 4: Removed rows where "Vehicle Type", "Booking ID", or "Customer ID" were NULL...........',
                  'red'))

    # Printing the total for this specific dataframe
    print(colored(f'Total number of records after Logic 4: {len(df_logic4)}', 'blue'))

except FileNotFoundError:
    print(colored(f"Error: The file '{filename}' was not found.", "red"))

    # This will still show the original high count, proving 'df' stayed the same
    print(colored(f'\nVerification - Original df count is still: {len(df)}', 'yellow'))