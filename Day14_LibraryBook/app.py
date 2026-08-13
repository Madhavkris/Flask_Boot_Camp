from flask import Flask,render_template,redirect,url_for,request,flash,get_flashed_messages
import database as dt
app = Flask(__name__)
app.secret_key="Book Registration"
dt.create_database()
@app.route('/addbook',methods=["GET","POST"])
def add_books():
    print("running")
    if request.method == "POST":
        title=request.form.get('title').title().strip()
        author=request.form.get('author').strip()
        isbn=request.form.get('isbn').strip()
        price = float(request.form.get('price'))
        if price > 0:
            books = dt.insert_book(title, author, isbn, price)
            flash('Book Added Successfully')
            return render_template('add_book.html',title=title,author=author,isbn=isbn,price=price)
        else:
            flash('Price cannot be negative')
    return render_template('add_book.html')
@app.route('/dashboard',methods=["GET","POST"])
def dashboard():
    books=dt.view_books()
    return render_template('dashboard.html',books=books)
if __name__=='__main__':
    app.run(debug=True)
