from sqlalchemy import text

from database.db import open_connection

def sql_search(sql):

    with open_connection() as conn:
        rows = conn.execute(
            text(sql)
        )

        return rows.fetchall()
