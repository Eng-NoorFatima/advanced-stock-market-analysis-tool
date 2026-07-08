import pandas as pd

def export_to_excel(df, filename):
    df.to_excel(filename, index=False)
    print(f"Report exported to {filename}")

# Example usage
# from database.database_setup import create_database_engine
# engine = create_database_engine()
# data = pd.read_sql('SELECT * FROM stocks', engine)
# export_to_excel(data, 'report.xlsx')
