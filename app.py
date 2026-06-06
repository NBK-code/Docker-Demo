from fastapi import FastAPI
import psycopg2
import os

app = FastAPI()

DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")


@app.get("/")
def home():
    return {"message": "FastAPI is connected to PostgreSQL"}


@app.get("/lookup/{x}")
def lookup(x: int):

    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

    cur = conn.cursor()

    cur.execute(
        "SELECT y FROM lookup_table WHERE x = %s",
        (x,)
    )

    result = cur.fetchone()

    cur.close()
    conn.close()

    if result:
        return {"x": x, "y": result[0]}

    return {"x": x, "y": 0}