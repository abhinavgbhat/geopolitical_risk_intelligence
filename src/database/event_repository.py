
from src.database.connection import get_connection
from src.models.event import Event


def save_events(events: list[Event]) -> int:
    """
    Save validated events into PostgreSQL.
    Skip duplicates and return the number of newly inserted records.
    """

    query = """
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
        ON CONFLICT (source_name, source_url)
        DO NOTHING
    """

    inserted_count = 0

    with get_connection() as connection:
        with connection.cursor() as cursor:

            for event in events:

                cursor.execute(
                    query,
                    (
                        event.title,
                        event.description,
                        event.country,
                        event.event_category,
                        event.source_name,
                        str(event.source_url),
                        event.event_date
                    )
                )

                if cursor.rowcount == 1:
                    inserted_count += 1

    return inserted_count
