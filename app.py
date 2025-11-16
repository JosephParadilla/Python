from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

DB_PATH = "db/students.db"
os.makedirs("db", exist_ok=True)
os.makedirs("static/uploads", exist_ok=True)

# Initialize database
def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                idno TEXT NOT NULL,
                lastname TEXT NOT NULL,
                firstname TEXT NOT NULL,
                course TEXT NOT NULL,
                level TEXT NOT NULL
            )
        """)
        conn.commit()

@app.route('/')
def index():
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        students = conn.execute("SELECT * FROM students").fetchall()
    return render_template('index.html', students=students, student=None)

@app.route('/add', methods=['POST'])
def add_student():
    idno = request.form['idno']
    lastname = request.form['lastname']
    firstname = request.form['firstname']
    course = request.form['course']
    level = request.form['level']

    with sqlite3.connect(DB_PATH, timeout=10) as conn:
        conn.execute(
            "INSERT INTO students (idno, lastname, firstname, course, level) VALUES (?, ?, ?, ?, ?)",
            (idno, lastname, firstname, course, level)
        )
        conn.commit()
    return redirect(url_for('index'))

@app.route('/edit/<int:id>')
def edit_student(id):
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        student = conn.execute("SELECT * FROM students WHERE id=?", (id,)).fetchone()
        students = conn.execute("SELECT * FROM students").fetchall()
    return render_template('index.html', student=student, students=students)

@app.route('/update/<int:id>', methods=['POST'])
def update_student(id):
    idno = request.form['idno']
    lastname = request.form['lastname']
    firstname = request.form['firstname']
    course = request.form['course']
    level = request.form['level']

    with sqlite3.connect(DB_PATH, timeout=10) as conn:
        conn.execute("""
            UPDATE students 
            SET idno=?, lastname=?, firstname=?, course=?, level=? 
            WHERE id=?
        """, (idno, lastname, firstname, course, level, id))
        conn.commit()
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete_student(id):
    with sqlite3.connect(DB_PATH, timeout=10) as conn:
        conn.execute("DELETE FROM students WHERE id=?", (id,))
        conn.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)