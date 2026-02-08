import os
import pandas as pd
from sqlalchemy import create_engine, text
import logging

# Configure Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class FoodDB:
    """
    Manages database connections and operations for the Food Wastage System.
    """
    def __init__(self, db_path='database/db_files/food_waste.db'):
        # Ensure the directory exists
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        
        # Create SQLAlchemy Engine (SQLite for local, can swap for MySQL connection string)
        self.connection_string = f'sqlite:///{db_path}'
        self.engine = create_engine(self.connection_string)
        
    def init_db(self, schema_path='database/sql_scripts/schema.sql'):
        """
        Initializes the database tables using the schema.sql file.
        """
        if not os.path.exists(schema_path):
            logger.error(f"Schema file not found at {schema_path}")
            return
            
        with self.engine.connect() as conn:
            with open(schema_path, 'r') as file:
                sql_script = file.read()
                # Split commands by semicolon for sqlite compatibility in some drivers
                commands = sql_script.split(';')
                for command in commands:
                    if command.strip():
                        conn.execute(text(command))
            conn.commit()
        logger.info("Database initialized successfully.")

    def load_data(self, df, table_name, if_exists='append'):
        """
        Loads a pandas DataFrame into a SQL table.
        """
        try:
            df.to_sql(table_name, self.engine, if_exists=if_exists, index=False)
            logger.info(f"Loaded {len(df)} rows into {table_name}")
        except Exception as e:
            logger.error(f"Error loading data into {table_name}: {e}")

    def run_query(self, query, params=None):
        """
        Executes a SQL query and returns the result as a DataFrame.
        """
        try:
            with self.engine.connect() as conn:
                # Use pandas read_sql for SELECT queries
                if query.strip().upper().startswith("SELECT"):
                    return pd.read_sql(text(query), conn, params=params)
                # Use execute for INSERT/UPDATE/DELETE
                else:
                    result = conn.execute(text(query), params=params or {})
                    conn.commit()
                    return result
        except Exception as e:
            logger.error(f"Query Execution Error: {e}")
            return None

if __name__ == "__main__":
    # Test initialization
    db = FoodDB()
    db.init_db()