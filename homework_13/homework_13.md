# Homework 13: Docker for Students REST API

A REST API from Homework 12 (Flask), running inside a Docker container
using Gunicorn on `0.0.0.0:8000`. Data is stored in the file
`students.csv`.

## Project Structure

``` text
homework_13/
├── app.py              # REST API
├── requirements.txt    # Dependencies: Flask, gunicorn
├── Dockerfile          # Image configuration
├── .dockerignore       # Files excluded from Docker during the build
├── homework_13.md      # Readme file
└── screenshots/        # Screenshots of Postman requests
```

## Endpoints

  Method   Path                          Action
  -------- ----------------------------- ---------------------------------------
  GET      `/students`                   Retrieve all students
  GET      `/students?last_name=Smith`   Search by last name
  GET      `/students/<id>`              Retrieve a student by ID
  POST     `/students`                   Create a new student
  PUT      `/students/<id>`              Update first name, last name, and age
  PATCH    `/students/<id>`              Update age
  DELETE   `/students/<id>`              Delete a student

POST and PUT requests accept `first_name`, `last_name`, and `age`. PATCH
requests accept only `age`. The `age` field must be an integer.

## Part 1. Dockerfile

-   Base image: `python:3.12-alpine`.
-   Dependencies are installed from `requirements.txt` in a separate
    layer.
-   The application runs under a non-root user named `appuser`.
-   The `students.csv` file is created in the `/data` directory.
-   Web server: Gunicorn, listening on `0.0.0.0:8000`, with a single
    worker to prevent simultaneous CSV modifications by multiple
    workers.

## Part 2. Building and Running the Container

Run the following commands from the `homework_13` directory.

Build the Docker image:

``` bash
docker build -t students-api .
```

Start the container:

``` bash
docker run -d -p 8000:8000 -v students-data:/data --name students students-api
```

Check the container status and logs:

``` bash
docker ps
docker logs students
```

The API is available at `http://localhost:8000/students`.

Stop and remove the container:

``` bash
docker stop students
docker rm students
```

## Postman Demonstration

The following screenshots were taken from the application deployed on
Render using this Dockerfile:

`https://homework-13.onrender.com/students`

### POST: Create the First Student (201 Created)

![POST -- First student](screenshots/post_test.png)

### POST: Create the Second Student (201 Created)

![POST -- Second student](screenshots/post_test_2.png)

### GET: Retrieve the List of Students (200 OK)

![GET -- Student list](screenshots/get_test.png)
