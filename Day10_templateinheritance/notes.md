# Flask Bootcamp - Day 11

# Topic
Template Inheritance (`layout.html`)

---

# Learning Objectives

By the end of this lesson, you will understand:

- Why Template Inheritance is needed
- `layout.html`
- `{% extends %}`
- `{% block %}`
- `{% endblock %}`
- Building reusable pages
- Professional Flask project structure

---

# Revision

Until now you know

✅ Routes

✅ Templates

✅ Variables

✅ Forms

✅ POST

✅ Redirect

✅ Flash Messages

✅ Jinja if

✅ Jinja for

Today we'll learn one of the most powerful features of Jinja.

---

# Step 1 - The Problem

Suppose your website has 5 pages.

```
Home

About

Contact

Login

Dashboard
```

Every page has

```
Navigation Bar

Footer

Title

CSS

JavaScript
```

Without Template Inheritance

Every HTML file contains

```html
<!DOCTYPE html>

<html>

<head>

<title>Student Management</title>

</head>

<body>

<nav>

Home

About

Contact

</nav>

...

<footer>

Copyright 2026

</footer>

</body>

</html>
```

Imagine writing this

5 times.

Or

20 times.

Very difficult.

---

# Real Problem

Suppose tomorrow you change

```
Student Management
```

to

```
College Management System
```

Now

You must edit

```
home.html

about.html

login.html

contact.html

dashboard.html
```

This wastes time.

---

# Solution

Create

```
layout.html
```

Only once.

Every page will reuse it.

---

# Project Structure

```
Flask_Project

│

├── app.py

│

└── templates

      │

      ├── layout.html

      ├── home.html

      ├── about.html

      ├── login.html

      └── contact.html
```

---

# Step 2 - layout.html

This is called

```
Base Template
```

Example

```html
<!DOCTYPE html>

<html>

<head>

<title>Student Management</title>

</head>

<body>

<h1>SVCE Student Management System</h1>

<hr>

{% block content %}

{% endblock %}

<hr>

<footer>

Copyright © 2026

</footer>

</body>

</html>
```

Notice

Only one new thing

```jinja
{% block content %}

{% endblock %}
```

Think of it as

```
Reserved Space
```

where child pages insert their content.

---

# Step 3 - home.html

Instead of writing

```html
<!DOCTYPE html>

<html>

<head>

...

<body>
```

we simply write

```jinja
{% extends "layout.html" %}

{% block content %}

<h2>Welcome Home</h2>

<p>This is Home Page.</p>

{% endblock %}
```

That's all.

---

# Step 4 - about.html

```jinja
{% extends "layout.html" %}

{% block content %}

<h2>About Us</h2>

<p>SVCE Flask Bootcamp</p>

{% endblock %}
```

---

# What Happens Internally?

```
layout.html

↓

Find

{% block content %}

↓

Insert

home.html

↓

Generate Final HTML

↓

Browser
```

---

# Visual Flow

```
layout.html

Header

Navbar

------------

Content Area

------------

Footer

        ▲

        │

home.html

about.html

login.html

contact.html
```

Only the content changes.

Everything else stays the same.

---

# Python

```python
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")
```

Nothing changes in Flask.

The magic happens inside Jinja.

---

# Why Professionals Use It

Imagine

50 pages.

Without inheritance

```
Header

Navbar

Footer
```

written

50 times.

With inheritance

Only

```
layout.html
```

contains them.

Every page becomes much smaller.

---

# Real Student Management System

Your project will have

```
Dashboard

↓

Add Student

↓

View Students

↓

Update Student

↓

Delete Student
```

Every page should have

```
Logo

Navigation

Footer
```

Instead of copying,

all pages will extend

```
layout.html
```

---

# Professional Folder Structure

```
Student_Management

│

├── app.py

├── database.py

│

├── static

│      ├── css

│      ├── js

│      └── images

│

└── templates

       ├── layout.html

       ├── home.html

       ├── login.html

       ├── dashboard.html

       ├── add_student.html

       ├── view_student.html

       ├── update_student.html

       └── delete_student.html
```

Notice

Every page extends

```
layout.html
```

---

# Flow

```
Browser

↓

render_template()

↓

home.html

↓

extends

↓

layout.html

↓

Insert Content

↓

Final HTML

↓

Browser
```

---

# Important Notes

## Base Template

```
layout.html
```

---

## Parent

```
layout.html
```

---

## Child

```
home.html
```

or

```
about.html
```

---

## Extends

```jinja
{% extends "layout.html" %}
```

---

## Block

```jinja
{% block content %}

{% endblock %}
```

---

# Mini Project

Create

```
layout.html
```

with

- Header
- Navigation
- Footer

Create

```
home.html
```

Display

```
Welcome Madhav
```

Create

```
about.html
```

Display

```
About Flask Bootcamp
```

Both pages must use

```
layout.html
```

---

# Homework

Create

A Student Management layout.

Navigation should contain

```
Home

Register Student

View Students

About
```

Create four pages.

All four must extend

```
layout.html
```

No repeated HTML.

---

# Professional Tips

### ✔ Keep common code in one place

Headers, footers, navigation bars, and page layouts belong in `layout.html`.

### ✔ Child pages should only contain page-specific content

Avoid duplicating HTML across multiple templates.

### ✔ Use meaningful block names

For larger projects, you'll often see blocks like:

```jinja
{% block title %}{% endblock %}

{% block content %}{% endblock %}

{% block scripts %}{% endblock %}
```

This makes templates easier to maintain.

---

# Interview Questions

1. What is Template Inheritance?

2. Why do we use `layout.html`?

3. What does `{% extends %}` do?

4. What is the purpose of `{% block %}`?

5. What are the advantages of Template Inheritance?

---

# Connection to Your Student Management System

You've already started using Template Inheritance in your own project:

```jinja
{% extends "layout.html" %}
```

and

```jinja
{% block content %}
```

That means you've already been applying this concept in practice.

From now on, every page you create—whether it's adding students, viewing records, updating data, or authentication—will build on this same layout, making your project cleaner, easier to maintain, and much closer to professional Flask applications.

# Author - Madhav Python Developer
