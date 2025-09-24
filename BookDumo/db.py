import sqlite3

def create_table():
    db = sqlite3.connect('database.db')
    query = """
    CREATE TABLE IF NOT EXISTS BOOKS
    (
     ID INTEGER PRIMARY KEY AUTOINCREMENT,
     NAME TEXT NOT NULL,
     PRICE INTEGER NOT NULL,
     CREATED_AT DATETIME DEFAULT CURRENT_TIMESTAMP,
     COMPLETED_AT DATETIME NOT NULL
    )
    """
    cur = db.cursor()
    cur.execute(query)
    db.commit()
    db.close()

def insert_book(name, completed_at, price):
    db = sqlite3.connect('database.db')
    query = """
    INSERT INTO BOOKS(NAME, COMPLETED_AT, PRICE)
    VALUES (?, ?, ?)
    """
    cur = db.cursor()
    cur.execute(query, (name, completed_at, price))
    db.commit()
    db.close()

def get_all_books():
    db = sqlite3.connect('database.db')
    query = 'SELECT ID,NAME, COMPLETED_AT, PRICE FROM BOOKS'
    cur = db.cursor()
    cur.execute(query)
    items_lst = cur.fetchall()
    db.close()
    return items_lst

def update_book(book_id, update_name, updated_completed_date, update_price):
    db = sqlite3.connect('database.db')
    query = "UPDATE BOOKS SET NAME=?, COMPLETED_AT=?, PRICE=? WHERE ID=?"
    cur = db.cursor()
    cur.execute(query, (update_name, updated_completed_date, update_price, book_id))
    db.commit()
    db.close()

def delete_book(book_id):
    db = sqlite3.connect('database.db')
    query = "DELETE FROM BOOKS WHERE ID=?"
    cur = db.cursor()
    cur.execute(query, (book_id,))
    db.commit()
    db.close()
