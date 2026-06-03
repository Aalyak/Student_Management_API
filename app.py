from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)
DB_NAME = "student_api.db"

@app.route('/')
def index():
    return render_template('index.html')
# Create table if not exists
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            course TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# CREATE student
@app.route('/students', methods=['POST'])
def add_student():
    data = request.json
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
        (data['name'], data['age'], data['course'])
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "Student added"}), 201

# READ all students
@app.route('/students', methods=['GET'])
def get_students():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    result = [dict(row) for row in rows]
    conn.close()
    return jsonify(result), 200

# READ one student
@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE id=?", (id,))
    row = cursor.fetchone()
    conn.close()
    return jsonify(dict(row) if row else {}), 200

# UPDATE student
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.json
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE students SET name=?, age=?, course=? WHERE id=?",
        (data['name'], data['age'], data['course'], id)
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "Student updated"}), 200

# DELETE student
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Student deleted"}), 200

if __name__ == '__main__':
    app.run(debug=True)
