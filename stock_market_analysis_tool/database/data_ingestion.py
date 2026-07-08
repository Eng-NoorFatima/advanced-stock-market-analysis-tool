import os
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError

def calculate_returns(df):
    if 'close' not in df.columns:
        raise ValueError("DataFrame must contain a 'close' column for returns calculation.")
    # Calculate percentage change for returns
    df['Returns'] = df['close'].pct_change()
    # Drop any resulting NaN values
    df = df.dropna()
    return df

def process_csv(file_path):
    try:
        # Ensure the file exists
        if not os.path.isfile(file_path):
            raise FileNotFoundError(f"No file found at {file_path}")

        print(f"Processing file: {file_path}")  # Debugging statement
        
        # Read CSV into DataFrame
        df = pd.read_csv(file_path)
        
        # Print initial rows for debugging
        print(f"Initial data:\n{df.head()}")

        # Calculate returns
        df = calculate_returns(df)
        
        # Print processed data for debugging
        print(f"Data after processing:\n{df.head()}")

        # Create a database connection using SQLAlchemy
        engine = create_engine('postgresql://admin:quest@localhost:8812/qdb')

        # Insert data into table 'stocks' in the QuestDB
        df.to_sql('stocks', engine, if_exists='append', index=False)
        
        print("Data inserted successfully")

    except FileNotFoundError as fnf_error:
        print(f"File not found: {fnf_error}")
    except pd.errors.EmptyDataError as ede_error:
        print(f"No data: {ede_error}")
    except pd.errors.ParserError as pe_error:
        print(f"Parsing error: {pe_error}")
    except SQLAlchemyError as db_error:
        print(f"Database error: {db_error}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Example usage:
# if __name__ == "__main__":
#     process_csv('path/to/your/data.csv')

