from flask import Flask
app=Flask(__name__)
#home page
@app.route("/")
def home():
    return "Hello Madhav!Welcome to Flask_BootCamp "
#about page
@app.route("/about")
def about():
    return "This is a About Page"
#contact page
@app.route("/contact")
def contact():
    return "Contact: madhavkrishm@gmail.com"
#courses page
@app.route("/courses")
def courses():
    return """Python\n
               Java\n
               C\n
               C++\n
               PHP\n
               JavaScript"""
#services
@app.route("/services")
def services():
    return "We provide the backend technology Services for the client!"
#bonus
@app.route("/student/<studentnm>/<branch>")
def student(studentnm, branch):
    branch = branch.upper()
    return (f"Name: {studentnm}\n\n"
            f"Branch:{branch}")

@app.route("/marks/<name>/<int:num>")
def marks(name,num):
   # num=int(num)
    return (f"Name: {name}\n\n"
            f"Marks:{num}")

@app.route("/add/<int:a>/<int:b>")
def add(a,b):
    #a=int(a)
    #b=int(b)
    return f"Answer: {a+b} "

if __name__=="__main__":
    app.run(debug=True)
