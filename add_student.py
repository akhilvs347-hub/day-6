from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/add-student', methods=['POST'])
def add_student():
    data = request.get_json()

    name = data.get('name')
    college = data.get('college')

    return jsonify({
        "message": "Student Added Successfully"
    })

if __name__ == "__main__":
    app.run(debug=True)