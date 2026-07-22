from flask import Flask,render_template,request,redirect,url_for
app = Flask(__name__)
@app.route("/",methods=['GET','POST'])
def home():
    if request.method=="POST":
        return redirect(url_for("success"))
    return render_template("home.html")
@app.route("/success")
def success():
    return render_template("success.html")
if __name__=="__main__":
    app.run(debug=True)
