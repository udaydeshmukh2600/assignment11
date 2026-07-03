def SumDigit(no):
    Sum = 0

    while no > 0:
        Digit = no % 10
        Sum = Sum + Digit
        no = no // 10

    return Sum


def main():
    Value = int(input("Enter a Number: "))

    Ret = SumDigit(Value)

    print("Sum of Digits is:", Ret)


if __name__ == "__main__":
    main()