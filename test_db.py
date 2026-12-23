import os

from dotenv import load_dotenv
from psycopg import connect

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

with connect(DATABASE_URL) as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT current_database(), current_user;")
        result = cur.fetchone()

        print("Database:", result[0])
        print("User:", result[1])