from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# 🔗 Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    port=3000,
    user="root",        # apna MySQL username
    password="1234",  # apna MySQL password
    database="todo_db"
)
cursor = conn.cursor(dictionary=True)

# 🏠 Home Page - Show all tasks
@app.route('/')
def index():
    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()
    return render_template('index.html', tasks=tasks)

# ➕ Add new task
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        cursor.execute("INSERT INTO tasks (title, description) VALUES (%s, %s)", (title, description))
        conn.commit()
        return redirect('/')
    return render_template('add.html')

# ✏️ Update task
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        status = request.form['status']
        cursor.execute("UPDATE tasks SET title=%s, description=%s, status=%s WHERE id=%s",
                       (title, description, status, id))
        conn.commit()
        return redirect('/')
    cursor.execute("SELECT * FROM tasks WHERE id=%s", (id,))
    task = cursor.fetchone()
    return render_template('update.html', task=task)

# ❌ Delete task
@app.route('/delete/<int:id>')
def delete(id):
    cursor.execute("DELETE FROM tasks WHERE id=%s", (id,))
    conn.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
