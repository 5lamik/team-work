def add(a, b):
    return a + b

def divide(a, b):
    return a / b

def run():
    print("=== Старт калькулятора ===")
    print("Сумма:", add(10, 5))
    print("Деление:", divide(10, 2))

if __name__ == "__main__":
    run()