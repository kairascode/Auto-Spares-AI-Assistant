
import sqlite3
import pandas as pd
import os
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_name=os.path.join(os.path.dirname(__file__), '..', '..', 'inventory.db')):
        self.db_name = db_name
        self.create_database()

    def create_database(self):
        """Initialize SQLite database and load inventory from CSV."""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()

            # Create parts table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS parts (
                    part_id INTEGER PRIMARY KEY,
                    brand TEXT,
                    part_name TEXT,
                    category TEXT,
                    price_kes REAL,
                    stock INTEGER,
                    location TEXT
                )
            ''')

            # Create interactions log table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS interactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    customer_query TEXT,
                    agent_response TEXT
                )
            ''')

            # Load CSV into parts table if empty
            cursor.execute("SELECT COUNT(*) FROM parts")
            if cursor.fetchone()[0] == 0:
                csv_path = os.path.join(os.path.dirname(__file__), '..', '..', 'parts_inventory.csv')
                
                #print(csv_path.capitalize)
                
                if not os.path.exists(csv_path):
                    raise FileNotFoundError(f"CSV file not found at: {csv_path}")
                try:
                    df = pd.read_csv(csv_path)
                    expected_columns = ['part_id', 'brand', 'part_name', 'category', 'price_kes', 'stock', 'location']
                    if not all(col in df.columns for col in expected_columns):
                        raise ValueError(f"CSV file must contain columns: {expected_columns}")
                    df.to_sql("parts", conn, if_exists="append", index=False)
                    print(f"Successfully loaded {len(df)} parts from {csv_path} into database")
                except pd.errors.EmptyDataError:
                    raise ValueError(f"CSV file at {csv_path} is empty")
                except pd.errors.ParserError:
                    raise ValueError(f"CSV file at {csv_path} has invalid format")

            conn.commit()
        except Exception as e:
            print(f"Error initializing database: {str(e)}")
            raise
        finally:
            conn.close()

    def query_parts(self, brand=None, part_name=None):
        """Query parts based on brand and/or part name."""
        try:
            conn = sqlite3.connect(self.db_name)
            query = "SELECT * FROM parts WHERE 1=1"
            params = []

            if brand:
                query += " AND brand LIKE ?"
                params.append(f"%{brand}%")
            if part_name:
                query += " AND part_name LIKE ?"
                params.append(f"%{part_name}%")

            df = pd.read_sql_query(query, conn, params=params)
            return df
        except Exception as e:
            print(f"Error querying parts: {str(e)}")
            return pd.DataFrame()
        finally:
            conn.close()

    def log_interaction(self, customer_query, agent_response):
        """Log customer interaction to database."""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cursor.execute(
                "INSERT INTO interactions (timestamp, customer_query, agent_response) VALUES (?, ?, ?)",
                (timestamp, customer_query, agent_response)
            )
            conn.commit()
        except Exception as e:
            print(f"Error logging interaction: {str(e)}")
        finally:
            conn.close()