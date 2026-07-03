def Reverse(no):
    Rev = 0

    while no > 0:
        Digit = no % 10
        Rev = Rev * 10 + Digit
        no = no // 10

    return Rev


def main():
    Value = int(input("Enter a Number: "))
    Ret = Reverse(Value)
    print("Reverse Number is:", Ret)


if __name__ == "__main__":
    main()