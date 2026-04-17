gitHub = "https://github.com/goreman359/Calculator"

def main():
    history = []  # список для хранения истории успешных операций

    print("Добро пожаловать в консольный калькулятор!")
    print("Поддерживаемые операции: +, -, *, /")

    while True:
        # Ввод первого числа с проверкой корректности
        while True:
            try:
                num1 = float(input("Введите первое число: "))
                break
            except ValueError:
                print("Ошибка: введите число.")

        # Ввод операции с проверкой допустимых знаков
        valid_ops = {'+', '-', '*', '/'}
        while True:
            op = input("Выберите операцию (+, -, *, /): ").strip()
            if op in valid_ops:
                break
            print("Ошибка: допустимые операции +, -, *, /")

        # Ввод второго числа с проверкой корректности
        while True:
            try:
                num2 = float(input("Введите второе число: "))
                break
            except ValueError:
                print("Ошибка: введите число.")

        # Обработка деления на ноль
        if op == '/' and num2 == 0:
            print("Ошибка: Деление на ноль.")
        else:
            # Вычисление результата
            if op == '+':
                result = num1 + num2
            elif op == '-':
                result = num1 - num2
            elif op == '*':
                result = num1 * num2
            elif op == '/':
                result = num1 / num2

            print(f"Результат: {result}")

            # Формирование строки для истории
            # Убираем лишние десятичные нули для красоты (например, 5.0 -> 5)
            num1_str = f"{num1:g}" if num1.is_integer() else str(num1)
            num2_str = f"{num2:g}" if num2.is_integer() else str(num2)
            result_str = f"{result:g}" if isinstance(result, float) and result.is_integer() else str(result)

            record = f"{num1_str} {op} {num2_str} = {result_str}"
            history.append(record)

        # Вопрос о продолжении работы
        while True:
            cont = input("Хотите продолжить? (да/нет): ").strip().lower()
            if cont in ('да', 'нет'):
                break
            print("Пожалуйста, введите 'да' или 'нет'.")

        if cont == 'нет':
            break
        print()  # пустая строка для читаемости

    # Вывод полной истории вычислений
    print("\nИстория вычислений:")
    if history:
        for entry in history:
            print(entry)
    else:
        print("(пусто)")

if __name__ == "__main__":
    main()