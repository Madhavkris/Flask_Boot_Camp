from flask import Flask,render_template,request
app=Flask(__name__)
@app.route("/")
def home():
    username=request.args.get("username")
    branch=request.args.get("branch")
    cgpa=request.args.get("cgpa")
    return render_template("home.html",username=username,branch=branch,cgpa=cgpa)
if __name__=="__main__":
    app.run(debug=True)