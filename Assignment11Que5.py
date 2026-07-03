def Palindrome(no):
    Temp = no
    Rev = 0

    while no > 0:
        Digit = no % 10
        Rev = Rev * 10 + Digit
        no = no // 10

    if Temp == Rev:
        return True
    else:
        return False


def main():
    Value = int(input("Enter a Number: "))

    Ret = Palindrome(Value)

    if Ret == True:
        print("Palindrome")
    else:
        print("Not Palindrome")


if __name__ == "__main__":
    main()