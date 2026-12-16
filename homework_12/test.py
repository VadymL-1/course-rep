import requests

BASE_URL = "http://127.0.0.1:5000/students"


RESULTS_FILE = "results.txt"

# Очищаємо results.txt перед новим запуском
open(RESULTS_FILE, "w", encoding="utf-8").close()


def show(title, response):
    """Друкує результат у консоль і дописує його у results.txt."""
    text = (
        f"\n=== {title} ===\n"
        f"Статус: {response.status_code}\n"
        f"Відповідь: {response.json()}"
    )
    print(text)
    with open(RESULTS_FILE, "a", encoding="utf-8") as f:
        f.write(text + "\n")


# 1. Отримати всіх студентів (GET)
show("1. GET всі студенти", requests.get(BASE_URL))

# 2. Створити трьох студентів (POST)
r1 = requests.post(BASE_URL, json={"first_name": "Іван", "last_name": "Петренко", "age": 20})
show("2.1 POST перший студент", r1)
r2 = requests.post(BASE_URL, json={"first_name": "Марія", "last_name": "Коваль", "age": 21})
show("2.2 POST другий студент", r2)
r3 = requests.post(BASE_URL, json={"first_name": "Олег", "last_name": "Шевченко", "age": 22})
show("2.3 POST третій студент", r3)

# Беремо id зі відповідей сервера, щоб тест працював навіть якщо в CSV вже були дані
id1 = r1.json()["id"]
id2 = r2.json()["id"]
id3 = r3.json()["id"]

# 3. Отримати всіх студентів (GET)
show("3. GET всі студенти", requests.get(BASE_URL))

# 4. Оновити вік другого студента (PATCH)
show("4. PATCH вік другого", requests.patch(f"{BASE_URL}/{id2}", json={"age": 25}))

# 5. Отримати інформацію про другого студента (GET)
show("5. GET другий студент", requests.get(f"{BASE_URL}/{id2}"))

# 6. Оновити ім'я, прізвище та вік третього студента (PUT)
show(
    "6. PUT третій студент",
    requests.put(f"{BASE_URL}/{id3}", json={"first_name": "Андрій", "last_name": "Мельник", "age": 30}),
)

# 7. Отримати інформацію про третього студента (GET)
show("7. GET третій студент", requests.get(f"{BASE_URL}/{id3}"))

# 8. Отримати всіх студентів (GET)
show("8. GET всі студенти", requests.get(BASE_URL))

# 9. Видалити першого студента (DELETE)
show("9. DELETE перший студент", requests.delete(f"{BASE_URL}/{id1}"))

# 10. Отримати всіх студентів (GET)
show("10. GET всі студенти", requests.get(BASE_URL))