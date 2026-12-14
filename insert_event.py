import psycopg

try:
    with psycopg.connect("dbname=geopolitical_risk") as connection:

        with connection.cursor() as cursor:

            cursor.execute(
                """
                INSERT INTO geopolitical_events (
                    title,
                    description,
                    country,
                    event_category,
                    source_name,
                    source_url,
                    event_date
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                RETURNING event_id;
                """,
                (
                    "Example: Critical mineral supply disruption",
                    "A hypothetical disruption affecting the international supply of critical minerals.",
                    "Democratic Republic of the Congo",
                    "Critical Minerals",
                    "Test Dataset",
                    "https://example.com",
                    "2026-12-14"
                )
            )

            event_id = cursor.fetchone()[0]

            print("Event successfully saved!")
            print("Generated event ID:", event_id)

except Exception as error:
    print("Something went wrong:")
    print(error)