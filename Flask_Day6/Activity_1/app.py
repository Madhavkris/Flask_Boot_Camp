from flask import Flask,render_template,redirect,url_for,request
app=Flask(__name__)
@app.route("/",methods=["GET","POST"])
def home():
    if request.method=="POST":
        return redirect(url_for('about'))
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")
@app.route("/contact")
def contact():
    return render_template("contact.html")
@app.route("/login",methods=["GET","POST"])
def login():
    if request.method=="POST":
        return redirect(url_for('dashboard'))
    return render_template("login.html")
@app.route("/dashboard",methods=["GET","POST"])
def dashboard():
    return render_template("dashboard.html")
if __name__=="__main__":
    app.run(debug=True)