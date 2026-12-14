
import psycopg


def get_connection():
    """
    Create and return a PostgreSQL connection.
    """

    connection = psycopg.connect(
        "dbname=geopolitical_risk"
    )

    return connection
