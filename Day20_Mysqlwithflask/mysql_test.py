import mysql.connector
import os
from  dotenv import load_dotenv
load_dotenv()
#connect to the mysql server
def get_connection():
    try:
        connection = mysql.connector.connect(
            # Read database configuration from environment variables
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )
        return connection
    except mysql.connector.Error as error:
        print(f"Database Error: {error}")
        return None
#search all the patient from the table and show them
def get_all_patients():
    connection=get_connection()
    if not connection:
        return None
    cursor = connection.cursor(dictionary=True)
    cursor.execute("select * from patients")
    results=cursor.fetchall()
    if results:
        print("\n-----All patients-----")
        for result in results:
            print(f"Name:{result['patient_name']}")
            print(f"Age:{result['age']}")
            print(f"Gender:{result['gender']}")
            print(f"Disease:{result['disease']}")
            print("-"*15)
    else:
        print("Data is not found!")
    cursor.close()
    connection.close()
#search the patient by patient_id
def get_patient_by_id(patient_id):
    connection=get_connection()
    if not connection:
        return None
    cursor = connection.cursor(dictionary=True)
    query="""select * from patients where patient_id =%s"""
    values=(patient_id,)
    cursor.execute(query,values)
    result=cursor.fetchone()
    if result:
        print(f"\n---patient found (ID:{patient_id})---")
        print(f"Name:{result['patient_name']}")
        print(f"Age:{result['age']}")
        print(f"Gender:{result['gender']}")
        print(f"Disease:{result['disease']}")
    else:
        print("Data is not found for the patient ID:", patient_id)
    cursor.close()
    connection.close()
#add patient to the table
def add_patient(name,age,gender,disease):
    connection=get_connection()
    if not connection:
        return None
    cursor = connection.cursor()
    try:
        query="""insert into patients(patient_name,age,gender,disease) values (%s,%s,%s,%s)"""
        values=(name,age,gender,disease)
        cursor.execute(query,values)
        connection.commit()
        print("Patient added successfully!")
    except mysql.connector.Error as error:
        print("Failed to add patient:", error)
    finally:
        cursor.close()
        connection.close()
#update patients_by_name
def update_patient_name(patient_name,patient_id):
    connection=get_connection()
    if not connection:
        return None
    cursor=connection.cursor(dictionary=True)
    query="""update patients set patient_name = %s where patient_id = %s"""
    values=(patient_name,patient_id)
    cursor.execute(query,values)
    connection.commit()
    print("Patient name updated successfully.")
    cursor.close()
    connection.close()

#update patients_by_gender
def update_patient_gender(patient_gender,patient_id):
    connection=get_connection()
    if not connection:
        return None
    cursor=connection.cursor(dictionary=True)
    query="""update patients set gender = %s where patient_id = %s"""
    values=(patient_gender,patient_id)
    cursor.execute(query,values)
    connection.commit()
    print("Patient gender updated successfully.")
    cursor.close()
    connection.close()

#update patients_by_age
def update_patient_age(patient_age,patient_id):
    connection=get_connection()
    if not connection:
        return None
    cursor=connection.cursor(dictionary=True)
    query="""update patients set age = %s where patient_id = %s"""
    values=(patient_age,patient_id)
    cursor.execute(query,values)
    connection.commit()
    print("Patient age updated successfully.")
    cursor.close()
    connection.close()

#update patients_by_disease
def update_patient_disease(patient_disease,patient_id):
    connection=get_connection()
    if not connection:
        return None
    cursor=connection.cursor(dictionary=True)
    query="""update patients set disease = %s where patient_id = %s"""
    values=(patient_disease,patient_id)
    cursor.execute(query,values)
    connection.commit()
    print("Patient disease updated successfully.")
    cursor.close()
    connection.close()

#delete patient
def delete_patient(patient_id):
    connection=get_connection()
    if not connection:
        return None
    try:
        cursor=connection.cursor()
        query="""delete from patients where patient_id= %s"""
        values=(patient_id,)
        cursor.execute(query,values)
        connection.commit()
        if cursor.rowcount>0:
            print(f"patient ID {patient_id} deleted successfully.")
        else:
            print(f"patient with patient ID:{patient_id} not found!")
        cursor.close()
    except mysql.connector.Error as error:
        print("Failed to delete patient:", error)
    finally:
         connection.close()

#command line interface
def main():
    while True:
           try:
               user_choice=int(input("""
            select any one option:
            1.view patients
            2.Add new patient
            3.Update patient by their ID
            4.search patient by their ID
            5.Delete patient by ID
            6.Exit
            """))
           except ValueError:
                print("please enter a valid number configuration")
                continue
           if user_choice==1:#view patients
               get_all_patients()
           elif user_choice==2:#add patient
               try:
                   patient_name = input("Enter patient name: ").strip().upper()
                   age = int(input("Enter patient age: "))
                   gender = input("Enter patient gender(M or F): ").upper()
                   disease = input("Enter the disease name:").strip().upper()
                   if len(gender) == 1 and 0 < len(patient_name) <= 100 and len(disease) <= 250:
                       add_patient(patient_name, age, gender, disease)
                   else:
                      print("Invalid data lengths or format")
               except ValueError as e:
                   print("Error occur during the adding patient:", e)
           elif user_choice==3:#update
               try:
                   patient_id = int(input("Enter patient ID: "))
                   while True:
                       choice=int(input("""
                       select which one you need to update 
                       1.Patient Name
                       2.Gender
                       3.Age
                       4.Disease
                       5.Exit
                       >>>"""))
                       if choice==1:
                           name=input("Enter patient name: ").strip().upper()
                           update_patient_name(name,patient_id)
                       elif choice==2:
                           gender=input("Select either (M/F): ").strip().upper()
                           update_patient_gender(gender,patient_id)
                       elif choice==3:
                           age=int(input("Enter patient age: "))
                           update_patient_age(age,patient_id)
                       elif choice==4:
                           disease=input("Enter the patient diseases").strip().upper()
                           update_patient_disease(disease,patient_id)
                       elif choice==5:
                           break
                       else:
                           print("Invalid Choice!")
               except ValueError:
                    print("Invalid numeric configuration input.")
           elif user_choice==4:#search_by id
               try:
                   patient_id = int(input("Enter patient ID to search: "))
                   get_patient_by_id(patient_id)
               except ValueError as e:
                   print("Incorrect patient ID:", e)
           elif user_choice==5:#delete_by_id
               try:
                   patient_id = int(input("Enter patient ID: "))
                   delete_patient(patient_id)
               except ValueError as e:
                   print("Incorrect patient ID:", e)
           elif user_choice==6:#exiting
               print("Exiting application.Thank you")
               break
           else:
               print("Invalid menu choice.please select 1-6")
    else:
        print("Invalid choice.")
if __name__=="__main__":
    main()