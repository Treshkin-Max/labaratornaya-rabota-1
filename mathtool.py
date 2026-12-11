import sys
import math

MAX_VALUE = 10000


def show_help():
    #справка, появляющаяся при запуске программы для помощи с вводом команд
    print("mathtool - решение уравнений A*x^2 + B*x + C = 0")
    print()
    print("Использование:")
    print("python mathtool.py")
    print("python mathtool.py --help")
    print("python mathtool.py solve")
    print("python mathtool.py solve -a 1 -b -3 -c 2")
    print()
    print("Коэффициенты должны быть целыми числами от -10000 до 10000.")


def solve_equation(a, b, c):
    # Проверка диапазона коэффициентов
    if abs(a) > MAX_VALUE or abs(b) > MAX_VALUE or abs(c) > MAX_VALUE:
        print("ОШИБКА: значение вне допустимого диапазона", file=sys.stderr)
        sys.exit(1)

    # Линейное уравнение
    if a == 0:
        if b == 0:
            print("ОШИБКА: это не уравнение, неизвестное отсутствует", file=sys.stderr)
            sys.exit(1)

        x = -c / b
        print("Линейное уравнение")
        print(f"x = {x:.3f}")
        return

    # Квадратное уравнение
    print("Квадратное уравнение")
    D = b * b - 4 * a * c
    print(f"D = {D}")

    if D > 0:
        x1 = (-b + math.sqrt(D)) / (2 * a)
        x2 = (-b - math.sqrt(D)) / (2 * a)
        print(f"x1 = {x1:.3f}")
        print(f"x2 = {x2:.3f}")
    elif D == 0:
        x = -b / (2 * a)
        print(f"x = {x:.3f}")
    else:
        print("Действительных корней нет")


def main():
    args = sys.argv[1:]

    # Если параметры не указаны, показываем справку
    if len(args) == 0 or args[0] == "--help":
        show_help()
        return

    if args[0] != "solve":
        print("ОШИБКА: неизвестная команда", file=sys.stderr)
        sys.exit(1)

    try:
        # Получаем коэффициенты с клавиатуры или из параметров
        if len(args) == 1:
            a = int(input("Введите A: "))
            b = int(input("Введите B: "))
            c = int(input("Введите C: "))
        elif len(args) == 7:
            if args[1] != "-a" or args[3] != "-b" or args[5] != "-c":
                print("ОШИБКА: неверные параметры", file=sys.stderr)
                sys.exit(1)

            a = int(args[2])
            b = int(args[4])
            c = int(args[6])
        else:
            print("ОШИБКА: неверный набор параметров", file=sys.stderr)
            sys.exit(1)

    except ValueError:
        print("ОШИБКА: коэффициент не является целым числом", file=sys.stderr)
        sys.exit(1)

    solve_equation(a, b, c)


if __name__ == "__main__":
    main()
