import csv
import os

from flask import Flask, jsonify, request

app = Flask(__name__)

CSV_FILE = "students.csv"
FIELDS = ["id", "first_name", "last_name", "age"]


# ---------- Робота з CSV ----------

def read_students():
    """Читає всіх студентів з CSV і повертає список словників."""
    if not os.path.exists(CSV_FILE):
        return []
    with open(CSV_FILE, newline="", encoding="utf-8") as f:
        students = []
        for row in csv.DictReader(f):
            row["id"] = int(row["id"])
            row["age"] = int(row["age"])
            students.append(row)
        return students


def write_students(students):
    """Повністю перезаписує CSV переданим списком студентів."""
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)


def find_student(students, student_id):
    """Шукає студента за id. Якщо не знайдено - повертає None."""
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def check_body(data, allowed_fields):
    """
    Перевіряє тіло запиту. Повертає текст помилки або None, якщо все гаразд.
    Тіло має містити РІВНО ті поля, що в allowed_fields.
    """
    if not data:
        return "Тіло запиту порожнє або не є JSON"

    unknown = set(data) - set(allowed_fields)
    if unknown:
        return f"Невідомі поля: {', '.join(unknown)}"

    missing = set(allowed_fields) - set(data)
    if missing:
        return f"Відсутні обов'язкові поля: {', '.join(missing)}"

    if not isinstance(data["age"], int):
        return "Поле age має бути цілим числом"

    return None


# ---------- GET ----------

@app.route("/students", methods=["GET"])
def get_students():
    students = read_students()

    # Пошук за прізвищем: GET /students?last_name=Іваненко
    last_name = request.args.get("last_name")
    if last_name:
        found = [s for s in students if s["last_name"] == last_name]
        if not found:
            return jsonify({"error": "Студентів з таким прізвищем не знайдено"}), 404
        return jsonify(found), 200

    return jsonify(students), 200


@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    student = find_student(read_students(), student_id)
    if student is None:
        return jsonify({"error": "Студента з таким ID не знайдено"}), 404
    return jsonify(student), 200


# ---------- POST ----------

@app.route("/students", methods=["POST"])
def create_student():
    data = request.get_json(silent=True)
    error = check_body(data, ["first_name", "last_name", "age"])
    if error:
        return jsonify({"error": error}), 400

    students = read_students()
    new_id = max((s["id"] for s in students), default=0) + 1

    student = {
        "id": new_id,
        "first_name": data["first_name"],
        "last_name": data["last_name"],
        "age": data["age"],
    }
    students.append(student)
    write_students(students)
    return jsonify(student), 201


# ---------- PUT ----------

@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    students = read_students()
    student = find_student(students, student_id)
    if student is None:
        return jsonify({"error": "Студента з таким ID не знайдено"}), 404

    data = request.get_json(silent=True)
    error = check_body(data, ["first_name", "last_name", "age"])
    if error:
        return jsonify({"error": error}), 400

    student["first_name"] = data["first_name"]
    student["last_name"] = data["last_name"]
    student["age"] = data["age"]
    write_students(students)
    return jsonify(student), 200


# ---------- PATCH ----------

@app.route("/students/<int:student_id>", methods=["PATCH"])
def update_age(student_id):
    students = read_students()
    student = find_student(students, student_id)
    if student is None:
        return jsonify({"error": "Студента з таким ID не знайдено"}), 404

    data = request.get_json(silent=True)
    error = check_body(data, ["age"])
    if error:
        return jsonify({"error": error}), 400

    student["age"] = data["age"]
    write_students(students)
    return jsonify(student), 200


# ---------- DELETE ----------

@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    students = read_students()
    student = find_student(students, student_id)
    if student is None:
        return jsonify({"error": "Студента з таким ID не знайдено"}), 404

    students.remove(student)
    write_students(students)
    return jsonify({"message": f"Студента з ID {student_id} успішно видалено"}), 200


if __name__ == "__main__":
    app.run(debug=True)