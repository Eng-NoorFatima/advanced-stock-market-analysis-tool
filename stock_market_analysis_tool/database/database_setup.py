from sqlalchemy import create_engine

def create_database_engine():
    # Connect to QuestDB
    return create_engine('postgresql://admin:quest@localhost:8812/qdb')

def create_table():
    engine = create_database_engine()
    with engine.connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS stocks (
                symbol SYMBOL,
                time TIMESTAMP,
                open DOUBLE,
                high DOUBLE,
                low DOUBLE,
                close DOUBLE,
                volume LONG,
                PRIMARY KEY (symbol, time)
            );
        """)

if __name__ == "__main__":
    create_table()
