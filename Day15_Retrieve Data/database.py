import sqlite3
import os
os.makedirs('Database', exist_ok=True)
DB_path='Database/database.db'
def create_database():
    conn = sqlite3.connect(DB_path)
    cursor=conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS  Patients(
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       patient_id TEXT UNIQUE,
       name TEXT,
       age INTEGER,
       blood_group TEXT)""")
    conn.commit()
    conn.close()
#---insert patients----
def insert_patients(patient_id,name,age,blood_group):
    conn = sqlite3.connect(DB_path)
    cursor=conn.cursor()
    query="INSERT INTO Patients (patient_id,name,age,blood_group) VALUES (?,?,?,?)"
    cursor.execute(query,(patient_id,name,age,blood_group))
    conn.commit()
    conn.close()
#---view patients---
def view_patients():
    conn = sqlite3.connect(DB_path)
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM Patients ORDER BY patient_id ASC")
    details=cursor.fetchall()
    conn.close()
    return details
#search patients
def get_patient_details(patient_id):
    conn = sqlite3.connect(DB_path)
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM Patients WHERE patient_id=?",(patient_id,))
    patient_data=cursor.fetchone()
    conn.close()
    return patient_data
def update_patient_byid(table_id,patient_id,name,age,blood_group):
    conn = sqlite3.connect(DB_path)
    cursor=conn.cursor()
    cursor.execute("""UPDATE Patients SET patient_id=?,name=?,age=?,blood_group=? WHERE id=?""",(patient_id,name,age,blood_group,table_id))
    patient_data=cursor.fetchone()
    conn.commit()
    conn.close()
    return patient_data

if __name__=='__main__':
    #insert_patients('p100','madhav',23,'A+')
    print(view_patients())
    print(update_patient_byid(1,'p110','radha',21,'O+'))
