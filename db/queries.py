# CREATE TABLE
create_items = """
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    purchased INTEGER DEFAULT 0
)
"""

# INSERT
insert_item = "INSERT INTO items (name) VALUES (?)"

# UPDATE
update_item = "UPDATE items SET purchased = ? WHERE id = ?"

# DELETE
delete_item = "DELETE FROM items WHERE id = ?"

# SELECT
select_all = "SELECT id, name, purchased FROM items"

select_purchased = "SELECT id, name, purchased FROM items WHERE purchased = 1"

select_unpurchased = "SELECT id, name, purchased FROM items WHERE purchased = 0"