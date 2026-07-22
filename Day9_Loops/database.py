import sqlite3
def create_database():
    conn=sqlite3.connect("database/students.db")
    cursor=conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS students ( ID INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL UNIQUE,NAME TEXT,ROLL_NUMBER TEXT UNIQUE,BRANCH TEXT,CGPA REAL NOT NULL )""")
    conn.commit()
    cursor.close()
    conn.close()
def insert_student(name,roll,branch,cgpa):
    conn=sqlite3.connect("database/students.db")
    cursor=conn.cursor()
    query="INSERT INTO students  (NAME,ROLL_NUMBER , BRANCH, CGPA) VALUES (?,?,?,?)"
    cursor.execute(query,(name,roll,branch,cgpa))
    conn.commit()
    cursor.close()
    conn.close()
def view_student():
    conn=sqlite3.connect("database/students.db")
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM students ORDER BY ID ")
    rows=cursor.fetchall()
    cursor.close()
    conn.close()
    return rows
if __name__=='__main__':
    create_database()
    view_student()