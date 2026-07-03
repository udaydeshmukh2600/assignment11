def CountDigit(no):
    Count = 0

    while no > 0:
        Count = Count + 1
        no = no // 10

    return Count


def main():
    Value = int(input("Enter a Number: "))

    Ret = CountDigit(Value)

    print("Count of Digits is:", Ret)


if __name__ == "__main__":
    main()