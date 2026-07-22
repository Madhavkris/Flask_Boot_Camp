from flask import Flask,render_template,request,redirect,url_for
app=Flask(__name__)
@app.route("/",methods=["GET","POST"])
def home():
    if request.method=="POST":
        age=int(request.form.get("age"))
        cgpa=float(request.form.get("cgpa"))
        student_name=request.form.get("student_name")
        return redirect(url_for("success",age=age,cgpa=cgpa,student_name=student_name))
    return render_template("home.html")
@app.route("/success")
def success():
    age=int(request.args.get("age"))
    cgpa=float(request.args.get("cgpa"))
    student_name=request.args.get("student_name")
    return render_template("success.html",age=age,cgpa=cgpa,student_name=student_name)
if __name__=="__main__":
    app.run(debug=True)