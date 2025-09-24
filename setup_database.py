import pandas as pd
import sqlite3
import os

CSV_FILE = 'tnea_data.csv'
DB_FILE = 'tnea.db'
TABLE_NAME = 'colleges'

def setup_database():
    """
    Reads college data from a CSV file and loads it into an SQLite database.
    This script should be run once to set up the database.
    """
    if not os.path.exists(CSV_FILE):
        print(f"Error: '{CSV_FILE}' not found. Please make sure the file is in the correct directory.")
        return

    try:
        # Read the data from the CSV file
        df = pd.read_csv(CSV_FILE)
        print(f"Successfully loaded '{CSV_FILE}'. Found {len(df)} records.")

        # Connect to the SQLite database (this will create the file if it doesn't exist)
        conn = sqlite3.connect(DB_FILE)
        
        # Write the data from the DataFrame to the SQLite table
        # 'if_exists='replace'' will drop the table first if it exists and create a new one
        df.to_sql(TABLE_NAME, conn, if_exists='replace', index=False)
        
        conn.close()
        
        print(f"Database '{DB_FILE}' created and populated successfully.")
        print(f"Data written to table '{TABLE_NAME}'.")

    except Exception as e:
        print(f"An error occurred during database setup: {e}")

if __name__ == '__main__':
    setup_database()