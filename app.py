from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample Data
student = {
    "id": 1,
    "name": "Rahul",
    "age": 21
}

course = {
    "id": 101,
    "course_name": "Python",
    "duration": "3 Months"
}

trainer = {
    "id": 201,
    "name": "John",
    "specialization": "Full Stack Development"
}

# Route 1: /student
@app.route('/student', methods=['GET'])
def get_student():
    return jsonify(student)

# Route 2: /course
@app.route('/course', methods=['GET'])
def get_course():
    return jsonify(course)

# Route 3: /trainer
@app.route('/trainer', methods=['GET'])
def get_trainer():
    return jsonify(trainer)

# Route 4: /add-student
@app.route('/add-student', methods=['POST'])
def add_student():
    data = request.get_json()

    return jsonify({
        "message": "Student information received successfully",
        "student": data
    }), 201

if __name__ == '__main__':
    app.run(debug=True)