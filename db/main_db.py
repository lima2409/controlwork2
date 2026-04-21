import sqlite3
from db import queries
from config import path_db


def init_db():
    conn = sqlite3.connect(path_db)
    cur = conn.cursor()

    cur.execute(queries.create_items)

    conn.commit()
    conn.close()


def add_item(name):
    conn = sqlite3.connect(path_db)
    cur = conn.cursor()

    cur.execute(queries.insert_item, (name,))

    conn.commit()
    conn.close()


def update_item(item_id, purchased):
    conn = sqlite3.connect(path_db)
    cur = conn.cursor()

    cur.execute(queries.update_item, (purchased, item_id))

    conn.commit()
    conn.close()


def delete_item(item_id):
    conn = sqlite3.connect(path_db)
    cur = conn.cursor()

    cur.execute(queries.delete_item, (item_id,))

    conn.commit()
    conn.close()


def get_items(filter_type):
    conn = sqlite3.connect(path_db)
    cur = conn.cursor()

    if filter_type == "all":
        cur.execute(queries.select_all)

    elif filter_type == "purchased":
        cur.execute(queries.select_purchased)

    elif filter_type == "unpurchased":
        cur.execute(queries.select_unpurchased)

    items = cur.fetchall()
    conn.close()

    return items