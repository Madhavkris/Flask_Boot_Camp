from flask import Flask,render_template,request,redirect,url_for,flash,get_flashed_messages
app = Flask(__name__)
app.secret_key= "development_secert_key"
@app.route('/',methods=["GET","POST"])
def home():
    #flash("Registration Successful")
    if request.method == "POST":
        username=request.form.get("username")
        email=request.form.get("email")
        password=request.form.get("password")
        flash("Registration Successful")
        return redirect(url_for("login"))
        #,username=username,password=password))
    return render_template('home.html')
@app.route('/login',methods=["GET","POST"])
def login():

    return render_template('login.html')
if __name__ == '__main__':
    app.run(debug=True)