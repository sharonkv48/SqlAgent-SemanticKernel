import sqlite3
import logging
from contextlib import contextmanager
from config.settings import settings

logger = logging.getLogger(__name__)

class DatabaseHandler:
    def __init__(self, db_path: str = None):
        self.db_path = db_path or str(settings.DB_FULL_PATH)

    @contextmanager
    def get_connection(self):
        """Yields a database connection ensuring it's closed after use."""
        conn = None
        try:
            conn = sqlite3.connect(self.db_path)
            # Return rows as dictionaries for easier processing
            conn.row_factory = sqlite3.Row
            yield conn
        except sqlite3.Error as e:
            logger.error(f"Database error: {e}")
            raise
        finally:
            if conn:
                conn.close()