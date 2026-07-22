from flask import Flask,render_template
app = Flask(__name__)
@app.route('/profile')
def profile():
    student_nm="Madhav"
    roll_number="23BFA04283"
    college="SVCE"
    branch="ECE"
    cgpa=8.87
    return render_template("profile.html",nm=student_nm,roll_number=roll_number,college=college,branch=branch,cgpa=cgpa)
if __name__=="__main__":
    app.run(debug=True)