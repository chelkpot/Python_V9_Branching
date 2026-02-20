# В этом файле необходимо реализовать функции task1() ... task10()
# НИЧЕГО НЕ УДАЛЯТЬ
def task1():
    n = int(input())
    if n % 2 == 0:
        print("Even")
    else:
        print("Odd")


def task2():
    age = int(input())
    if age < 18:
        print("Minor")
    elif age <= 64:
        print("Adult")
    else:
        print("Senior")


def task3():
    a = float(input())
    op = input()
    b = float(input())

    match op:
        case "+":
            print(a + b)
        case "-":
            print(a - b)
        case "*":
            print(a * b)
        case "/":
            print(a / b)


def task4():
    a = int(input())
    b = int(input())
    c = int(input())

    if a >= b and a >= c:
        print(a)
    elif b >= a and b >= c:
        print(b)
    else:
        print(c)


def task5():
    year = int(input())

    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print("Leap year")
    else:
        print("Not leap year")


def task6():
    t = int(input())

    if t < 0:
        print("Freezing")
    elif t <= 20:
        print("Cool")
    elif t <= 30:
        print("Warm")
    else:
        print("Hot")


def task7():
    score = int(input())

    if score >= 90:
        print("A")
    elif score >= 75:
        print("B")
    elif score >= 60:
        print("C")
    elif score >= 40:
        print("D")
    else:
        print("F")


def task8():
    day = int(input())

    match day:
        case 1:
            print("Monday")
        case 2:
            print("Tuesday")
        case 3:
            print("Wednesday")
        case 4:
            print("Thursday")
        case 5:
            print("Friday")
        case 6:
            print("Saturday")
        case 7:
            print("Sunday")


def task9():
    a = float(input())
    b = float(input())
    c = float(input())

    if a + b > c and a + c > b and b + c > a:
        print("Triangle exists")
    else:
        print("Triangle does not exist")


def task10():
    s = input()

# Weak: длина меньше 8
    if len(s) < 8:
        print("Weak")
# Strong: длина >= 8 и есть хотя бы одна заглавная буква и хотя бы одна цифра
    elif s.isupper() and s.isdigit():  # строго упрощённая демонстрация
        print("Strong")
# Medium: длина >= 8 и состоит только из цифр
    elif s.isdigit():
        print("Medium")
# Любые другие случаи, которые прбошли выше
    else:
        print("Weak")
