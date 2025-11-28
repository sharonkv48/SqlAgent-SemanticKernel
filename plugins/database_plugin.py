import json
import logging
from semantic_kernel.functions import kernel_function
from utils.db_handler import DatabaseHandler

logger = logging.getLogger(__name__)

class DatabasePlugin:
    def __init__(self):
        self.db = DatabaseHandler()

    @kernel_function(description="Gets the DDL (CREATE TABLE) statements for all tables to understand the schema.")
    def get_table_schemas(self) -> str:
        """Retrieves schema info for all tables."""
        schemas = []
        query = "SELECT sql FROM sqlite_master WHERE type='table';"
        
        try:
            with self.db.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(query)
                rows = cursor.fetchall()
                for row in rows:
                    if row['sql']:
                        schemas.append(row['sql'])
            return "\n\n".join(schemas)
        except Exception as e:
            logger.error(f"Error fetching schema: {e}")
            return f"Error fetching schema: {str(e)}"

    @kernel_function(description="Executes a SELECT SQL query and returns the results.")
    def execute_query(self, query: str) -> str:
        """Executes a read-only SQL query."""
        # safety check
        normalized_query = query.strip().lower()
        if any(cmd in normalized_query for cmd in ['insert ', 'update ', 'delete ', 'drop ', 'alter ']):
            return "Error: Only SELECT queries are allowed."

        try:
            with self.db.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(query)
                rows = cursor.fetchall()
                
                # Convert rows to list of dicts
                results = [dict(row) for row in rows]
                
                # Limit results to prevent context overflow
                if len(results) > 50:
                    results = results[:50]
                    results.append({"warning": "Result truncated to 50 rows."})
                    
                return json.dumps(results, default=str)
        except Exception as e:
            logger.error(f"SQL Execution Error: {e}")
            return f"SQL Error: {str(e)}"