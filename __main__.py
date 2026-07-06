from . import add, division, minus, multiplication


def main():
    a = 10
    b = 2

    print(f"{a} + {b} = {add(a, b)}")
    print(f"{a} - {b} = {minus(a, b)}")
    print(f"{a} * {b} = {multiplication(a, b)}")
    print(f"{a} / {b} = {division(a, b)}")


if __name__ == "__main__":
    main()