import logging
import sqlite3
from connect import create_connection, database


def run_query(query_file: str):
    try:
        with open(query_file, "r", encoding="utf-8") as f:
            query = f.read()

        with create_connection(database) as conn:
            if conn is not None:
                c = conn.cursor()
                try:
                    c.execute(query)
                    result = c.fetchall()
                    print(result)
                except sqlite3.DatabaseError as e:
                    logging.error(e)
                finally:
                    c.close()
            else:
                print("Error! cannot create the database connection.")
    except RuntimeError as err:
        logging.error(err)


if __name__ == "__main__":
    run_query("queries/query_01.sqlite")
