from flask import Flask

app = Flask(__name__)

# Задание 1: Простые маршруты
@app.route("/hello")
def hello():
    return "Hello, world!"

@app.route("/info")
def info():
    return "This is an informational page."

# Задание 2: Динамические маршруты
@app.route("/calc/<addend_1>/<addend_2>")
def calculate_sum(addend_1, addend_2):
    try:
        addend_1, addend_2 = int(addend_1), int(addend_2)
        return f"The sum of {addend_1} and {addend_2} is {addend_1 + addend_2}."
    except ValueError:
        return "Invalid input.", 400

# Задание 3: Создайте маршрут /reverse/, который переворачивает текст
@app.route("/reverse/")
@app.route("/reverse/<text_to_reverse>")
def reverse(text_to_reverse=""):
    if text_to_reverse == "":
        return "Invalid input.", 400
    return text_to_reverse[::-1]

# Задание 4: Реализуйте маршрут /user//, возвращающий:
# "Hello, {name}. You are {age} years old."
@app.route("/user/<name>/<age>")
def greet_with_age(name, age):
    try:
        age = int(age)
        if age < 0:
            raise ValueError
        return f"Hello, {name}. You are {age} years old."
    except ValueError:
        return "Invalid age input.", 400

if __name__ == "__main__":
    app.run(debug=True)