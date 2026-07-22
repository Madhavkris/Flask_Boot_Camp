from flask import Flask, render_template, request,flash,get_flashed_messages,redirect,url_for
import database as dt
app = Flask(__name__)
app.secret_key="development_key"
dt.create_database()
@app.route('/',methods=['GET','POST'])
def home():
    if request.method == 'POST':
            nm=request.form.get('nm').upper()
            roll=request.form.get('roll').upper().strip()
            branch=request.form.get('branch').upper().strip()
            cgpa=float(request.form.get('cgpa'))
            try:
              dt.insert_student(nm,roll,branch,cgpa)
              flash('Student Inserted')
              return redirect(url_for('view'))
            except Exception as e:
                flash(f'Erorr :could not insert student: {e}')
            return render_template('home.html',nm=nm)
    return render_template('home.html')
@app.route('/view',methods=['GET','POST'])
def view():
    student_list=dt.view_student()
    return render_template('view.html',student_list=student_list)
if __name__=='__main__':
    app.run(debug=True)


