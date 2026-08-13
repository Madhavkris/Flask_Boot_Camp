import sqlite3
from flask import Flask,request,redirect,url_for,render_template,flash,get_flashed_messages
import database as dt
app = Flask(__name__)
dt.create_database()
app.secret_key="Patient keys"
#--dashboard----
@app.route('/')
@app.route('/dashboard',methods=["GET","POST"])
def dashboard():
    return render_template('dashboard.html')
#register
@app.route('/add_patient',methods=["GET","POST"])
def add_patient():
    if request.method =="POST":
        patient_age=0
        patient_id=request.form.get("patient_id").strip().upper()
        patient_name=request.form.get("patient_name").strip().upper()
        patient_blood_type=request.form.get("patient_blood_type")
        try:
            if len(patient_id)==4 and patient_id[1:].isalnum():
                patient_age = int(request.form.get("patient_age"))
            else:
                flash("Patient id must be 4 characters long.")
                raise ValueError
        except ValueError:
            flash('Patient age must be an integer')
            return render_template('add_patient.html')
        if patient_age < 0 or patient_age >110:
            flash('patient age must be between 0 and 110')
            return redirect(url_for('add_patient'))
        try:
            dt.insert_patients(patient_id,patient_name,patient_age,patient_blood_type)
            flash('Patient Added Successfully')
            return redirect(url_for('view_patient'))
        except sqlite3.IntegrityError:
             flash('Patient ID already exists')
             return render_template('add_patient.html')
    return render_template('add_patient.html')
#search
@app.route('/search_patient',methods=["GET","POST"])
def search_patient():
    patient_details=None
    if request.method =="POST":
        patient_id=request.form.get("patient_id").strip().upper()
        patient_details=dt.get_patient_details(patient_id)
        if patient_details is None:
            flash('Patient Not Found!')
    return render_template('search_patient.html',patient_details=patient_details)

#update
@app.route('/update_patients/<int:table_id>',methods=["GET","POST"])
def update_patients(table_id):
    patient=dt.get_patient_details(table_id)
    if patient is None:
        flash('Patient Not Found!')
        return redirect(url_for('view_patient'))
    if request.method =="POST":
        new_id=request.form.get("patient_id").strip().upper()
        patient_name=request.form.get("patient_name").strip().upper()
        patient_blood_type=request.form.get("patient_blood_type")
        try:
            patient_age = int(request.form.get("patient_age"))
        except ValueError:
            flash('Patient age must be an integer')
            return render_template('update.html',patient=patient)
        if patient_age < 0 or patient_age >110:
            flash('patient age must be between 0 and 110')
            return redirect(url_for('update_patients',id=id))
        try:
            dt.update_patient_byid(table_id,new_id,patient_name,patient_age,patient_blood_type)
            flash('Patient Updated Successfully')
            return redirect(url_for('view_patient'))
        except sqlite3.IntegrityError:
            flash('Patient ID  already exists')
            return render_template('update_patients.html',patient=patient)
    return render_template('update_patients.html',patient=patient)

#view
@app.route('/view_patient',methods=["GET","POST"])
def view_patient():
    patient_details=dt.view_patients()
    return render_template('view_patient.html',patient_details=patient_details)
if __name__ == '__main__':
    app.run(debug=True)
