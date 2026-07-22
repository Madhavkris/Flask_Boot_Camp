# Flask Bootcamp - Day 8

# Topic
Flash Messages (`flash()`, `get_flashed_messages()`)

---

# Learning Objectives

By the end of this lesson you will understand:

- What Flash Messages are
- Why Flash Messages are used
- `flash()`
- `get_flashed_messages()`
- `secret_key`
- Success Messages
- Error Messages
- Validation Messages

---

# Real World Problem

Suppose a user fills a registration form.

```
Name : Madhav

Email : madhav@gmail.com

Password : ********
```

User clicks

```
Register
```

Student gets added to the database.

The page redirects to

```
/login
```

Question

How will the user know that registration was successful?

Without Flash Messages

```
User

↓

Register

↓

Redirect

↓

Login Page
```

The login page opens normally.

The user has no idea whether:

- Registration succeeded
- Registration failed
- Server crashed

---

# Solution

Display a message.

```
✅ Registration Successful

Please Login
```

This temporary message is called a

# Flash Message

---

# What is Flash?

Flash means

> Store a message for the next request only.

After it is displayed once,

it disappears automatically.

Think

```
POST

↓

flash()

↓

Redirect

↓

GET

↓

Display Message

↓

Delete Message
```

---

# Why Flash?

Suppose

```
Registration Successful
```

If we simply pass it as a variable

```python
return render_template(
    "login.html",
    message="Registration Successful"
)
```

After redirect,

the variable is lost.

Flash solves this problem.

---

# New Function

```python
flash()
```

Example

```python
flash("Registration Successful")
```

This stores the message.

---

# Another New Function

```python
get_flashed_messages()
```

This retrieves the stored message.

---

# One More Requirement

Flask needs a

```python
secret_key
```

Example

```python
app = Flask(__name__)

app.secret_key = "mysecretkey"
```

Without this

Flash Messages will not work.

Why?

Because Flask stores the messages securely inside the user's session.

---

# Project Structure

```
Flask_Day8

│

├── app.py

│

└── templates

      │

      ├── register.html

      └── login.html
```

---

# register.html

```html
<!DOCTYPE html>

<html>

<body>

<h2>Registration</h2>

<form method="POST">

<input
type="text"
name="username"
placeholder="Enter Name">

<br><br>

<input
type="submit"
value="Register">

</form>

</body>

</html>
```

---

# login.html

```html
<!DOCTYPE html>

<html>

<body>

<h2>Login Page</h2>

{% for message in get_flashed_messages() %}

<p style="color:green;">

{{ message }}

</p>

{% endfor %}

</body>

</html>
```

Notice

Today we used

```jinja
{% for %}
```

Don't worry.

We'll study loops in detail tomorrow.

For now

just understand

Flask gives the messages one by one.

---

# app.py

```python
from flask import Flask
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import flash

app = Flask(__name__)

app.secret_key = "mysecretkey"

@app.route("/", methods=["GET","POST"])

def register():

    if request.method == "POST":

        flash("Registration Successful")

        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login")

def login():

    return render_template("login.html")


if __name__ == "__main__":

    app.run(debug=True)
```

---

# Flow

```
User

↓

Register Form

↓

POST

↓

flash()

↓

Redirect

↓

GET

↓

Login Page

↓

Display Message

↓

Message Deleted
```

---

# Types of Flash Messages

## Success

```python
flash("Student Added Successfully")
```

---

## Error

```python
flash("Invalid Password")
```

---

## Warning

```python
flash("Please Fill All Fields")
```

---

## Information

```python
flash("Profile Updated")
```

---

# Why Secret Key?

Imagine

```
Message

↓

Browser

↓

Flask
```

Flask signs this information using

```
secret_key
```

This prevents users from modifying session data.

Never expose your real secret key in a public project.

---

# Mini Project

Create

```
Student Registration
```

Fields

- Name
- Roll Number

Requirements

- Submit using POST
- Flash

```
Student Registered Successfully
```

- Redirect to

```
/login
```

- Display the flash message.

---

# Homework

Build

## Login System

If

Email

or

Password

is empty

Flash

```
Please fill all fields.
```

Otherwise

Flash

```
Login Successful.
```

Redirect to

```
Dashboard
```

---

# Important Notes

### Flash Message

Temporary message displayed only once.

---

### flash()

Stores the message.

---

### get_flashed_messages()

Displays the message.

---

### secret_key

Required for sessions and flash messages.

---

### Redirect

Flash messages are mainly used with redirect.

---

# Interview Questions

### 1.

What is a Flash Message?

---

### 2.

Why do we need `secret_key`?

---

### 3.

Why do we use Flash instead of passing variables?

---

### 4.

Does a Flash Message remain forever?

---

### 5.

Which Flask feature stores Flash Messages?

(Hint: Sessions)
# Connection to Your Student Management System
Soon your Student Management System will behave like this:
Student Added

↓

Flash

↓

"Student Added Successfully"

↓

Redirect

↓

Student List

Instead of silently returning to another page, the application will clearly tell the user what happened.

This is a standard feature in professional web applications and greatly improves the user experience.