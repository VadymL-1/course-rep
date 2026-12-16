# REST API – Student Management System

## Task Description

Develop a REST API for managing students using Python and the Flask web framework.

Student records are stored in the repository file [`students.csv`](students.csv). The file uses the CSV format. Each student has the following fields:

- `id`
- `first_name`
- `last_name`
- `age`

The API supports GET, POST, PUT, PATCH, DELETE requests.

## Project Structure

```text
REST_API/
├── app.py
├── test_requests.py
├── students.csv
├── results.txt
├── requirements.txt
├── README.md
└── screenshots/
    ├── homework_12_01.png
    └── homework_12_02.png
```

## Implemented Functionality

### GET – Retrieve Students

- Retrieve all students.
- Retrieve a student by ID.
- Retrieve students by last name.
- Return an error when the requested student or last name is not found.

### POST – Create a Student

- Create a new student.
- Generate the ID automatically, incrementing from the current maximum ID.
- Accept `first_name`, `last_name`, and `age`.
- Reject missing fields and unsupported fields.
- Return the created student's information.

### PUT – Update Student

- Update a student's `first_name`, `last_name`, and `age` by ID.
- Return an error if the student does not exist.
- Validate the request body and return the updated student.

### PATCH – Partially Update Student

- Update a student's `age` by ID.
- Return an error if the student does not exist.
- Validate the request body and return the updated student.

### DELETE – Delete Student

- Delete a student by ID.
- Return an error if the student does not exist.
- Confirm successful deletion.

## API Testing

The test script uses the Python `requests` library to exercise the API. The required test sequence is:

1. Retrieve all existing students (GET).
2. Create three students (POST).
3. Retrieve all students (GET).
4. Update the second student's age (PATCH).
5. Retrieve the second student (GET).
6. Update the third student's first name, last name, and age (PUT).
7. Retrieve the third student (GET).
8. Retrieve all students (GET).
9. Delete the first created student (DELETE).
10. Retrieve all students again (GET).

The execution output is displayed in the terminal and saved to [`results.txt`](results.txt).

## Installation and Execution

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd <repository-folder>
```

### 2. Install dependencies

Install the project dependencies listed in [`requirements.txt`](requirements.txt):

```bash
pip install -r requirements.txt
```

### 3. Start the Flask API

```bash
python3 app.py
```

Keep the Flask server running.

### 4. Run the API tests

Open a second terminal and execute:

```bash
python3 test_requests.py
```

After the tests finish, review the output in the terminal and in `results.txt`.

## Screenshots

The following screenshots are included in the `screenshots/` directory.

### Screenshot 1

![Homework 12 – Screenshot 1](screenshots/homework_12_01.png)

### Screenshot 2

![Homework 12 – Screenshot 2](screenshots/homework_12_02.png)

## Project Files and Deliverables

Click any filename below to open that file directly in this GitHub repository:

- [`app.py`](app.py) – Flask REST API implementation.
- [`test_requests.py`](test_requests.py) – API testing script using `requests`.
- [`students.csv`](students.csv) – CSV file used for student data persistence.
- [`results.txt`](results.txt) – Output from the API tests.
- [`requirements.txt`](requirements.txt) – Python dependencies.
- [`screenshots/`](screenshots/) – Screenshots demonstrating the project.
- [`README.md`](README.md) – Project documentation.

---

**Project Goal:** Practice building a REST API with Flask, handling HTTP methods, validating request data, persisting records in a CSV file, and testing API endpoints with Python's `requests` library.
