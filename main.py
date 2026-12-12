def add(a, b):
    return a + b

def divide(a, b):
    if b == 0:
        return "Ошибка: деление на ноль"
    return a / b

def multiply(a, b):
    return a * b

print("Калькулятор запущен")
print("Сумма:", add(10, 5))
print("Деление:", divide(10, 2))
print("Умножение:", multiply(10, 5))