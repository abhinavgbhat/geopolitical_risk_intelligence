import psycopg

try:
    connection = psycopg.connect(
        "dbname=geopolitical_risk"
    )

    print("Successfully connected to PostgreSQL!")

    connection.close()

except Exception as error:
    print("Database connection failed:")
    print(error)