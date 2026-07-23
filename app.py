from flask import Flask, request, jsonify, render_template
import seating, reports
import json, os

app = Flask(__name__)

STUDENTS_FILE = "students.json"

if not os.path.exists(STUDENTS_FILE):
    with open(STUDENTS_FILE, "w") as f:
        json.dump({}, f)

def load_students():
    with open(STUDENTS_FILE, "r") as f:
        return json.load(f)

def save_students(students):
    with open(STUDENTS_FILE, "w") as f:
        json.dump(students, f)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add_student", methods=["POST"])
def add_student():
    students = load_students()
    data = request.json
    sid = data["id"]
    students[sid] = {"name": data["name"], "subject": data["subject"]}
    save_students(students)
    return jsonify({"message": "Student added"})

@app.route("/delete_student/<sid>", methods=["DELETE"])
def delete_student(sid):
    students = load_students()
    if sid in students:
        del students[sid]
        save_students(students)
        return jsonify({"message": "Deleted"})
    return jsonify({"error": "Not found"}), 404

@app.route("/update_student/<sid>", methods=["PUT"])
def update_student(sid):
    students = load_students()
    if sid in students:
        data = request.json
        students[sid].update(data)
        save_students(students)
        return jsonify({"message": "Updated"})
    return jsonify({"error": "Not found"}), 404

@app.route("/allocate_seats", methods=["POST"])
def allocate_seats():
    students = load_students()
    seating_plan = seating.allocate(students)
    with open("seating_plan.txt", "w") as f:
        f.write(str(seating_plan))
    return jsonify(seating_plan)

@app.route("/search_student/<sid>", methods=["GET"])
def search_student(sid):
    students = load_students()
    if sid in students:
        return jsonify(students[sid])
    return jsonify({"error": "Not found"}), 404

@app.route("/reports", methods=["GET"])
def generate_reports():
    students = load_students()
    seating_plan = seating.allocate(students)
    report = reports.generate(students, seating_plan)
    return jsonify(report)

if __name__ == "__main__":
    app.run(debug=True)
