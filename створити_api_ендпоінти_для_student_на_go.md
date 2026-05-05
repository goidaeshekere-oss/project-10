from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
db = SQLAlchemy(app)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    grade = db.Column(db.Integer, nullable=False)

@app.route('/students', methods=['GET'])
def get_students():
    students = Student.query.all()
    return jsonify([{'id': student.id, 'name': student.name, 'email': student.email, 'grade': student.grade} for student in students])

@app.route('/students/<int:student_id>', methods=['GET'])
def get_student(student_id):
    student = Student.query.get(student_id)
    if student:
        return jsonify({'id': student.id, 'name': student.name, 'email': student.email, 'grade': student.grade})
    else:
        return jsonify({'error': 'Student not found'}), 404

@app.route('/students', methods=['POST'])
def create_student():
    data = request.get_json()
    student = Student(name=data['name'], email=data['email'], grade=data['grade'])
    db.session.add(student)
    db.session.commit()
    return jsonify({'id': student.id, 'name': student.name, 'email': student.email, 'grade': student.grade}), 201

@app.route('/students/<int:student_id>', methods=['PUT'])
def update_student(student_id):
    student = Student.query.get(student_id)
    if student:
        data = request.get_json()
        student.name = data['name']
        student.email = data['email']
        student.grade = data['grade']
        db.session.commit()
        return jsonify({'id': student.id, 'name': student.name, 'email': student.email, 'grade': student.grade})
    else:
        return jsonify({'error': 'Student not found'}), 404

@app.route('/students/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    student = Student.query.get(student_id)
    if student:
        db.session.delete(student)
        db.session.commit()
        return jsonify({'message': 'Student deleted'}), 204
    else:
        return jsonify({'error': 'Student not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)