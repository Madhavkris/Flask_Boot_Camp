# Flask Bootcamp - Day 9

# Topic
Jinja Loops (`for` Loop)

---

# Learning Objectives

By the end of this lesson, you will understand:

- Why Jinja loops are needed
- `for` loop syntax
- Displaying lists
- Displaying dictionaries
- `loop.index`
- Dynamic HTML generation
- Using loops in tables

---

# Revision

Until now you have learned

✅ Routes

✅ Templates

✅ Variables

✅ GET

✅ POST

✅ redirect()

✅ url_for()

✅ if

✅ elif

✅ else

✅ Flash Messages

Today we'll learn something that almost every Flask application uses.

---

# Step 1 - The Problem

Suppose your Flask application has these students.

```python
students = [
    "Madhav",
    "Rahul",
    "Ravi",
    "Suresh"
]
```

Question:

How can we display all students?

One way is

```html
<h2>Madhav</h2>

<h2>Rahul</h2>

<h2>Ravi</h2>

<h2>Suresh</h2>
```

Looks okay...

But imagine

100 students.

Should we write

```html
<h2>Student1</h2>

<h2>Student2</h2>

...

<h2>Student100</h2>
```

Impossible.

---

# Solution

Repeat HTML automatically.

Jinja provides

```
for loop
```

---

# Python

```python
students = [
    "Madhav",
    "Rahul",
    "Ravi"
]

for student in students:
    print(student)
```

Output

```
Madhav

Rahul

Ravi
```

---

# Jinja

```jinja
{% for student in students %}

<h2>{{ student }}</h2>

{% endfor %}
```

Exactly the same idea.

---

# Syntax

```jinja
{% for variable in collection %}

HTML

{% endfor %}
```

Remember

Every `for` must end with

```jinja
{% endfor %}
```

---

# Example 1

## app.py

```python
from flask import Flask
from flask import render_template

app = Flask(__name__)

@app.route("/")
def home():

    students = [
        "Madhav",
        "Rahul",
        "Ravi",
        "Suresh"
    ]

    return render_template(
        "home.html",
        students=students
    )

if __name__=="__main__":
    app.run(debug=True)
```

---

## home.html

```html
<!DOCTYPE html>

<html>

<body>

{% for student in students %}

<h2>{{ student }}</h2>

{% endfor %}

</body>

</html>
```

Output

```
Madhav

Rahul

Ravi

Suresh
```

Notice

One loop generated four headings.

---

# Step 2 - loop.index

Sometimes we need numbering.

Output

```
1. Madhav

2. Rahul

3. Ravi
```

Jinja provides

```
loop.index
```

Example

```jinja
{% for student in students %}

{{ loop.index }}

{{ student }}

{% endfor %}
```

Output

```
1 Madhav

2 Rahul

3 Ravi
```

Remember

```
loop.index
```

starts from

```
1
```

---

# loop.index0

Sometimes we need

```
0

1

2

3
```

Use

```jinja
loop.index0
```

---

# Step 3 - Display as List

```html
<ul>

{% for student in students %}

<li>{{ student }}</li>

{% endfor %}

</ul>
```

Output

• Madhav

• Rahul

• Ravi

---

# Step 4 - Display in Table

HTML

```html
<table border="1">

<tr>

<th>No</th>

<th>Name</th>

</tr>

{% for student in students %}

<tr>

<td>{{ loop.index }}</td>

<td>{{ student }}</td>

</tr>

{% endfor %}

</table>
```

Output

| No | Name |
|----|------|
|1|Madhav|
|2|Rahul|
|3|Ravi|

---

# Step 5 - List of Dictionaries

Instead of

```python
students = [
    "Madhav",
    "Rahul"
]
```

Real applications use

```python
students = [

{
    "name":"Madhav",
    "cgpa":8.9
},

{
    "name":"Rahul",
    "cgpa":8.4
},

{
    "name":"Ravi",
    "cgpa":9.2
}

]
```

Now

```jinja
{% for student in students %}

{{ student.name }}

{{ student.cgpa }}

{% endfor %}
```

Output

```
Madhav 8.9

Rahul 8.4

Ravi 9.2
```

---

# Real Student Management System

Imagine your database returns

```python
students = [

{
"name":"Madhav",
"branch":"ECE"
},

{
"name":"Rahul",
"branch":"CSE"
}

]
```

Jinja

```jinja
<table>

<tr>

<th>Name</th>

<th>Branch</th>

</tr>

{% for student in students %}

<tr>

<td>{{ student.name }}</td>

<td>{{ student.branch }}</td>

</tr>

{% endfor %}

</table>
```

Instead of writing HTML repeatedly,

Jinja generates all rows automatically.

---

# Flow

```
Python List

↓

render_template()

↓

Jinja for loop

↓

Repeated HTML

↓

Browser
```

---

# Important Notes

## Python

```python
for x in students:
```

---

## Jinja

```jinja
{% for x in students %}
```

---

Print variable

```jinja
{{ x }}
```

---

End loop

```jinja
{% endfor %}
```

---

Number

```jinja
loop.index
```

---

# Mini Project

Create

```
Student List
```

Python

```python
students = [

"Madhav",

"Rahul",

"Ravi",

"Suresh"

]
```

Display

```
1 Madhav

2 Rahul

3 Ravi

4 Suresh
```

using

```
loop.index
```

---

# Homework

Create a Student Result Table.

Python

```python
students = [

{
"name":"Madhav",
"cgpa":8.8,
"branch":"ECE"
},

{
"name":"Rahul",
"cgpa":9.2,
"branch":"CSE"
},

{
"name":"Ravi",
"cgpa":7.9,
"branch":"IT"
}

]
```

Display

|No|Name|Branch|CGPA|

using

```
loop.index
```

Bonus

If

CGPA ≥ 9

Display

```
Excellent
```

Else if

CGPA ≥ 8

Display

```
Very Good
```

Else

```
Good
```

using yesterday's `if` lesson.

---

# Interview Questions

1. Why do we use a Jinja `for` loop?

2. What is the difference between Python's `for` loop and Jinja's `for` loop?

3. What does `loop.index` return?

4. What is the difference between `loop.index` and `loop.index0`?

5. Why are loops important when displaying database records?

---

# Connection to Your Student Management System

This is the first major concept that directly connects to database development.

Later, when SQLite returns:

```python
students = db.fetchall()
```

you won't manually create rows.

Instead, you'll simply write:

```jinja
{% for student in students %}
```

and Jinja will generate one table row for every student in the database.

This is exactly how professional Flask CRUD applications display records.