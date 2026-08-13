import sqlite3
import os
os.makedirs('Database/database',exist_ok=True)
def create_database():
    connection=sqlite3.connect('Database/database.db',timeout=20)
    cursor=connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Books(
            Id INTEGER PRIMARY KEY AUTOINCREMENT,
            Title TEXT NOT NULL,
            Author TEXT NOT NULL,
            ISBN TEXT NOT NULL UNIQUE,
            Price REAL NOT NULL)
        """)
    connection.commit()
    connection.close()
def insert_book(title,author,isbn,price):
    connection=sqlite3.connect('Database/database.db',timeout=20)
    cursor=connection.cursor()
    try:
        query="INSERT INTO Books (Title,Author,ISBN,Price) values (?,?,?,?)"
        cursor.execute(query,(title,author,isbn,price))
        connection.commit()
        connection.close()
    except sqlite3.IntegrityError:
        print("Book already exists")
def view_books():
    connection=sqlite3.connect('Database/database.db',timeout=20)
    cursor=connection.cursor()
    cursor.execute("SELECT * FROM Books ORDER BY ID ASC")
    results=cursor.fetchall()
    connection.close()
    return results
if __name__=='__main__':
    create_database()
    print("Databse Executing..")

