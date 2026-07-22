from  flask import Flask,render_template,request
app=Flask(__name__)
@app.route('/',methods=['GET','POST'])
def home():
    if request.method=="POST":
        username=request.form.get("username")
        branch=request.form.get("branch")
        cgpa=request.form.get("cgpa")
        roll=request.form.get("roll")
        return render_template('home.html',username=username,branch=branch,cgpa=cgpa,roll=roll)
    return render_template('home.html')
if __name__=="__main__":
    app.run(debug=True)